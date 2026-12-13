import streamlit as st
import pandas as pd
from datetime import date
import plotly.express as px
from training_generator import generate_training_plan

from database import (
    connect_mysql,
    get_training_plans,
    get_planned_workouts,
    get_workout_types,
    update_planned_workout,
    delete_planned_workout,
    add_planned_workout,
    get_runner_profile,
    save_generated_workouts
)

st.set_page_config(
    page_title="Training Plan",
    layout="wide"
)

st.title("Training Plan")

if "plan_message" in st.session_state:
    st.success(st.session_state.pop("plan_message"))

if "runner_id" not in st.session_state:
    st.warning("Select a runner on the dashboard first.")
    st.stop()

runner_id = st.session_state["runner_id"]
password = st.session_state["mysql_password"]
selected_runner = st.session_state["selected_runner"]

st.subheader(selected_runner)

connection = connect_mysql(password)

plans = get_training_plans(connection, runner_id)
workout_types = get_workout_types(connection)

if not plans:
    connection.close()
    st.info("No training plans available.")
    st.stop()

plan_options = {
    f"{p['race_name']} - {p['race_date']} "
    f"(ID: {p['plan_id']})": p
    for p in plans
}

selected_plan = st.selectbox(
    "Select Training Plan",
    list(plan_options.keys())
)

plan = plan_options[selected_plan]

planned_workouts = get_planned_workouts(
    connection, plan["plan_id"]
)

connection.close()

goal_time = plan["goal_time_secs"]
goal_pace = round(plan["goal_pace"])

weeks_remaining = max(
    0, (plan["race_date"] - date.today()).days / 7
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Race Date", str(plan["race_date"]))

col2.metric(
    "Goal Time",
    f"{goal_time // 3600}:"
    f"{(goal_time % 3600) // 60:02d}:"
    f"{goal_time % 60:02d}"
)

col3.metric(
    "Goal Pace",
    f"{goal_pace // 60}:{goal_pace % 60:02d}/mi"
)

col4.metric(
    "Weeks Remaining",
    f"{weeks_remaining:.1f}"
)

st.divider()
st.subheader("Workout Schedule")

if planned_workouts:

    schedule = pd.DataFrame(planned_workouts)

    st.dataframe(
        schedule[[
            "workout_date",
            "workout_type_name",
            "target_distance",
            "target_pace_secs",
            "status"
        ]],
        hide_index=True,
        width="stretch"
    )

else:
    st.info("No workouts scheduled.")

st.divider()
st.subheader("Manage Workouts")

unfinished = [
    w for w in planned_workouts
    if w["status"] == "Incomplete"
]

if unfinished:

    workout_options = {
        f"{w['workout_date']} - "
        f"{w['workout_type_name']} - "
        f"{w['target_distance']} mi "
        f"(ID: {w['planned_workout_id']})": w
        for w in unfinished
    }

    selected_workout = st.selectbox(
        "Select Workout to Modify",
        list(workout_options.keys())
    )

    workout = workout_options[selected_workout]

    type_options = {
        t["workout_type_name"]: t["workout_type_id"]
        for t in workout_types
    }

    with st.form(
        f"edit_workout_{workout['planned_workout_id']}"
    ):

        workout_type = st.selectbox(
            "Workout Type",
            list(type_options.keys()),
            index=list(type_options.keys()).index(
                workout["workout_type_name"]
            )
        )

        workout_date = st.date_input(
            "Workout Date",
            value=workout["workout_date"]
        )

        target_distance = st.number_input(
            "Target Distance (Miles)",
            min_value=0.01,
            value=float(workout["target_distance"]),
            step=0.1
        )

        pace = workout["target_pace_secs"] or 0

        col1, col2 = st.columns(2)

        pace_minutes = col1.number_input(
            "Target Pace Minutes",
            min_value=0,
            value=pace // 60
        )

        pace_seconds = col2.number_input(
            "Target Pace Seconds",
            min_value=0,
            max_value=59,
            value=pace % 60
        )

        instructions = st.text_area(
            "Workout Instructions",
            value=workout["workout_instructions"] or "",
            max_chars=500
        )

        update = st.form_submit_button(
            "Update Workout",
            type="primary"
        )

    if update:

        target_pace = pace_minutes * 60 + pace_seconds

        if not plan["start_date"] <= workout_date < plan["race_date"]:

            st.error("Workout must be within the training plan dates.")

        else:

            connection = connect_mysql(password)

            try:

                update_planned_workout(
                    connection,
                    workout["planned_workout_id"],
                    type_options[workout_type],
                    workout_date,
                    target_distance,
                    target_pace if target_pace > 0 else None,
                    instructions
                )

                st.session_state["plan_message"] = "Workout updated."
                st.rerun()

            except Exception as e:

                connection.rollback()
                st.error(str(e))

            finally:

                connection.close()

    confirm_delete = st.checkbox(
        "Confirm deletion of selected workout",
        key=f"delete_{workout['planned_workout_id']}"
    )

    if st.button("Delete Workout", disabled=not confirm_delete):

        connection = connect_mysql(password)

        try:

            affected = delete_planned_workout(
                connection,
                workout["planned_workout_id"]
            )

            if affected:
                st.session_state["plan_message"] = "Workout deleted."
                st.rerun()
            else:
                st.warning("Workout could not be deleted.")

        except Exception as e:

            connection.rollback()
            st.error(str(e))

        finally:

            connection.close()

else:

    st.info("No unfinished workouts to modify.")


st.divider()
st.subheader("Add New Workout")

type_options = {
    t["workout_type_name"]: t["workout_type_id"]
    for t in workout_types
}

with st.form("add_workout_form"):

    new_type = st.selectbox(
        "Workout Type",
        list(type_options.keys())
    )

    new_date = st.date_input(
        "Scheduled Date",
        value=date.today()
    )

    new_distance = st.number_input(
        "Target Distance (Miles)",
        min_value=0.01,
        value=5.0,
        step=0.1
    )

    col1, col2 = st.columns(2)

    new_pace_minutes = col1.number_input(
        "Target Pace Minutes",
        min_value=0,
        value=9
    )

    new_pace_seconds = col2.number_input(
        "Target Pace Seconds",
        min_value=0,
        max_value=59,
        value=0
    )

    new_instructions = st.text_area(
        "Workout Instructions",
        max_chars=500
    )

    add = st.form_submit_button(
        "Add Workout",
        type="primary"
    )

if add:

    new_pace = new_pace_minutes * 60 + new_pace_seconds

    if not plan["start_date"] <= new_date < plan["race_date"]:

        st.error("Workout must be within the training plan dates.")

    else:

        connection = connect_mysql(password)

        try:

            add_planned_workout(
                connection,
                plan["plan_id"],
                type_options[new_type],
                new_date,
                new_distance,
                new_pace if new_pace > 0 else None,
                new_instructions
            )

            st.session_state["plan_message"] = "Workout added."
            st.rerun()

        except Exception as e:

            connection.rollback()
            st.error(str(e))

        finally:

            connection.close()

st.divider()
st.subheader("Generate Personalized Training Plan")

connection = connect_mysql(password)

runner = get_runner_profile(connection, runner_id)

connection.close()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Current Weekly Mileage",
    f"{runner['cur_weekly_mileage'] or 0} mi"
)

col2.metric(
    "Longest Recent Run",
    f"{runner['longest_recent_run'] or 0} mi"
)

col3.metric(
    "Experience",
    runner["experience_level"]
)

col4.metric(
    "Running Days",
    plan["running_days_per_week"]
)

generator_key = f"generated_plan_{runner_id}_{plan['plan_id']}"

if st.button("Generate Training Plan", type="primary"):

    generated = generate_training_plan(runner, plan)

    existing_dates = {
        w["workout_date"] for w in planned_workouts
    }

    generated = [
        w for w in generated
        if w["workout_date"] not in existing_dates
    ]

    st.session_state[generator_key] = generated

    if not generated:
        st.warning(
            "No new workouts could be generated. "
            "Check your runner profile, race date "
            "and existing schedule."
        )

generated = st.session_state.get(generator_key, [])

if generated:

    preview = pd.DataFrame(generated)

    st.subheader("Generated Plan Preview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "New Workouts",
        len(preview)
    )

    col2.metric(
        "Total Planned Mileage",
        f"{preview['target_distance'].sum():.1f} mi"
    )

    col3.metric(
        "Longest Scheduled Run",
        f"{preview['target_distance'].max():.1f} mi"
    )

    projected = preview.groupby(
        "week", as_index=False
    )["target_distance"].sum()

    fig = px.line(
        projected,
        x="week",
        y="target_distance",
        markers=True,
        labels={
            "week": "Training Week",
            "target_distance": "Weekly Mileage"
        },
        title="Projected Training Mileage"
    )

    st.plotly_chart(fig, width="stretch")

    preview["target_pace"] = preview[
        "target_pace_secs"
    ].apply(
        lambda p: f"{p // 60}:{p % 60:02d}/mi"
    )

    st.dataframe(
        preview[[
            "week",
            "workout_date",
            "workout_type",
            "target_distance",
            "target_pace"
        ]],
        hide_index=True,
        width="stretch"
    )

    type_options = {
        t["workout_type_name"].lower():
        t["workout_type_id"]
        for t in workout_types
    }

    missing_types = {
        w["workout_type"]
        for w in generated
        if w["workout_type"].lower() not in type_options
    }

    if missing_types:

        st.error(
            f"Missing workout types: {', '.join(missing_types)}"
        )

    else:

        if st.button("Save Generated Plan", type="primary"):

            for workout in generated:

                workout["workout_type_id"] = type_options[
                    workout["workout_type"].lower()
                ]

            connection = connect_mysql(password)

            try:

                added = save_generated_workouts(
                    connection,
                    plan["plan_id"],
                    generated
                )

                st.session_state.pop(generator_key, None)

                st.session_state["plan_message"] = (
                    f"{added} new workouts added successfully."
                )

                st.rerun()

            except Exception as e:

                connection.rollback()
                st.error(str(e))

            finally:

                connection.close()

    if st.button("Discard Generated Plan"):

        st.session_state.pop(generator_key, None)
        st.rerun()
        