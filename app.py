import streamlit as st
import pandas as pd
import plotly.express as px

from database import (
    connect_mysql,
    connect_firestore,
    get_runners,
    get_workout_performance,
    get_workout_splits,
    get_recent_journal,
    get_weekly_summary,
    get_uncompleted_workouts,
    log_workout
)

st.set_page_config(
    page_title="Marathon Training Dashboard",
    layout="wide"
)

st.title("Marathon Training Dashboard")

st.write("Personalized marathon training and performance analysis")
st.sidebar.header("Database Connection")

password = st.sidebar.text_input(
    "MySQL Password",
    type="password",
    value=st.session_state.get("mysql_password", "")
)

if not password:
    st.info("Enter your MySQL password to continue.")
    st.stop()

connection = connect_mysql(password)
db = connect_firestore()
runners = get_runners(connection)

runner_options = {
    runner["f_name"] + " " + runner["l_name"]:
    runner["runner_id"]
    for runner in runners
}

runner_names = list(runner_options.keys())

previous_runner = st.session_state.get(
    "selected_runner"
)

selected_runner = st.sidebar.selectbox(
    "Select Runner",
    runner_names,
    index=runner_names.index(previous_runner)
    if previous_runner in runner_names else 0
)

runner_id = runner_options[selected_runner]

st.session_state["runner_id"] = runner_id
st.session_state["selected_runner"] = selected_runner
st.session_state["mysql_password"] = password

st.header(selected_runner)

workouts = pd.DataFrame(
    get_workout_performance(connection, runner_id)
)

weekly = pd.DataFrame(
    get_weekly_summary(connection, runner_id)
)

uncompleted = get_uncompleted_workouts(
    connection, runner_id
)
connection.close()

if not weekly.empty:

    weekly = weekly.groupby(
        "week_start",
        as_index=False
    ).agg({
        "planned_mileage": "sum",
        "actual_mileage": "sum",
        "planned_workouts": "sum",
        "completed_workouts": "sum"
    })

    weekly["completion_percentage"] = (
        weekly["completed_workouts"] /
        weekly["planned_workouts"] * 100
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Planned Mileage",
        f"{weekly['planned_mileage'].sum():.1f} mi"
    )

    col2.metric(
        "Total Planned Workouts",
        int(weekly["planned_workouts"].sum())
    )

    col3.metric(
        "Remaining Workouts",
        len(uncompleted)
    )

if not workouts.empty:

    total_distance = workouts["actual_distance"].sum()
    total_workouts = len(workouts)
    average_difficulty = workouts["perceived_difficulty"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Mileage", f"{total_distance:.1f} mi")
    col2.metric("Completed Workouts", total_workouts)
    col3.metric("Average Difficulty", f"{average_difficulty:.1f}/10")

    st.subheader("Workout History")
    st.dataframe(workouts)



    st.subheader("Planned vs. Actual Distance")

    workouts["target_distance"] = workouts["target_distance"].astype(float)
    workouts["actual_distance"] = workouts["actual_distance"].astype(float)

    fig = px.bar(
        workouts,
        x="workout_date",
        y=["target_distance", "actual_distance"],
        barmode="group",
        labels={
            "workout_date": "Workout Date",
            "value": "Distance (Miles)",
            "variable": "Distance Type"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No completed workouts found.")

st.subheader("Weekly Training Progress")

if not weekly.empty:

    weekly["planned_mileage"] = weekly["planned_mileage"].astype(float)
    weekly["actual_mileage"] = weekly["actual_mileage"].astype(float)

    fig = px.bar(
        weekly,
        x="week_start",
        y=["planned_mileage", "actual_mileage"],
        barmode="group",
        labels={
            "week_start": "Training Week",
            "value": "Mileage",
            "variable": "Mileage Type"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No weekly training data available.")



st.subheader("Weekly Training Completion")

if not weekly.empty and not workouts.empty:

    selected_week = st.selectbox(
        "Select Training Week",
        weekly["week_start"].tolist()
    )

    week_start = pd.Timestamp(selected_week)
    week_end = week_start + pd.Timedelta(days=6)

    planned_mileage = float(
        weekly.loc[
            weekly["week_start"] == selected_week,
            "planned_mileage"
        ].sum()
    )

    week_workouts = workouts.copy()

    week_workouts["actual_date"] = pd.to_datetime(
        week_workouts["actual_date"]
    )

    week_workouts = week_workouts[
        (week_workouts["actual_date"] >= week_start) &
        (week_workouts["actual_date"] <= week_end)
    ]

    days = pd.date_range(week_start, week_end)

    daily_mileage = (
        week_workouts.groupby("actual_date")["actual_distance"]
        .sum()
        .reindex(days, fill_value=0)
        .astype(float)
    )

    if planned_mileage > 0:

        completion = daily_mileage.cumsum() / planned_mileage * 100

        graph_data = pd.DataFrame({
            "date": days,
            "completion": completion.values})
        
        def format_workout(row):
            pace = round(
                row["duration_secs"] / float(row["actual_distance"])
            )

            minutes = pace // 60
            seconds = pace % 60

            return (
                f"{row['workout_type_name']}<br>"
                f"Distance: {row['actual_distance']:.2f} mi<br>"
                f"Pace: {minutes}:{seconds:02d}/mi"
            )

        week_workouts["workout_details"] = (
            week_workouts.apply(format_workout, axis=1)
        )

        daily_details = (
            week_workouts.groupby("actual_date")["workout_details"]
            .agg("<br><br>".join)
        )

        graph_data["workout_details"] = (
            graph_data["date"].map(daily_details)
            .fillna("No completed workout")
        )
        

        fig = px.line(
            graph_data,
            x="date",
            y="completion",
            markers=True,
            custom_data=["workout_details"],
            labels={
                "date": "Training Day",
                "completion": "Weekly Completion (%)"
            }
        )

        fig.update_traces(
            hovertemplate=(
                "<b>%{x|%A, %b %d}</b><br>"
                "%{customdata[0]}<br>"
                "Weekly Completion: %{y:.1f}%"
                "<extra></extra>"
            ),
            marker=dict(size=9)
        )

        fig.add_hline(
            y=100,
            line_dash="dash",
            annotation_text="Weekly Goal"
        )

        fig.update_xaxes(
            dtick=86400000,
            tickformat="%a %b %d"
        )

        st.plotly_chart(fig, width="stretch")

    else:
        st.info("No mileage planned for this week.")

st.divider()
st.subheader("Individual Workout Analysis")

if not workouts.empty:

    workout_options = {
        f"{w['actual_date']} - "
        f"{w['workout_type_name']} - "
        f"{w['actual_distance']} mi "
        f"(ID: {w['completed_workout_id']})": w
        for w in workouts.to_dict("records")
        if pd.notna(w["completed_workout_id"])
    }

    if workout_options:

        selected = st.selectbox(
            "Select Workout to Analyze",
            list(workout_options.keys())
        )

        workout = workout_options[selected]

        splits = get_workout_splits(
            db, int(workout["completed_workout_id"])
        )

        if splits:

            split_data = pd.DataFrame(splits)
            split_data = split_data.sort_values("mile")

            split_data["pace_secs"] = (
                split_data["duration_secs"] /
                split_data["distance"]
            )

            split_data["pace"] = split_data["pace_secs"].apply(
                lambda p: f"{round(p) // 60}:{round(p) % 60:02d}/mi"
            )

            fig = px.line(
                split_data,
                x="mile",
                y="pace_secs",
                markers=True,
                custom_data=["pace", "distance"],
                labels={
                    "mile": "Workout Split",
                    "pace_secs": "Pace (Seconds per Mile)"
                },
                title="Workout Pace by Split"
            )

            fig.update_traces(
                hovertemplate=(
                    "Split: %{x}<br>"
                    "Pace: %{customdata[0]}<br>"
                    "Distance: %{customdata[1]} mi"
                    "<extra></extra>"
                ),
                marker=dict(size=9)
            )

            fig.update_yaxes(autorange="reversed")
            fig.update_xaxes(dtick=1)

            st.plotly_chart(fig, width="stretch")

            st.dataframe(
                split_data[[
                    "mile",
                    "distance",
                    "duration_secs",
                    "pace"
                ]],
                hide_index=True,
                width="stretch"
            )

        else:
            st.info("No split data recorded for this workout.")

    else:
        st.info("No completed workouts available.")

