import streamlit as st

from database import (
    connect_mysql,
    get_uncompleted_workouts,
    log_workout
)

st.set_page_config(
    page_title="Log Workout",
    layout="wide"
)

st.title("Log Completed Workout")
st.write("Record your completed training session.")

if "runner_id" not in st.session_state:
    st.warning("Select a runner on the dashboard first.")
    st.stop()

runner_id = st.session_state["runner_id"]
password = st.session_state["mysql_password"]
selected_runner = st.session_state["selected_runner"]

st.subheader(f"Runner: {selected_runner}")

connection = connect_mysql(password)

uncompleted = get_uncompleted_workouts(
    connection, runner_id
)

connection.close()

if st.session_state.pop("workout_saved", False):
    st.success("Workout successfully logged!")

if uncompleted:

    workout_options = {
        f"{w['workout_date']} - "
        f"{w['workout_type_name']} - "
        f"{w['target_distance']} mi "
        f"(ID: {w['planned_workout_id']})": w
        for w in uncompleted
    }

    selected = st.selectbox(
        "Select Planned Workout",
        list(workout_options.keys())
    )

    planned = workout_options[selected]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Workout Type",
        planned["workout_type_name"]
    )

    col2.metric(
        "Target Distance",
        f"{planned['target_distance']} mi"
    )

    target_pace = planned["target_pace_secs"]

    if target_pace is not None:
        col3.metric(
            "Target Pace",
            f"{target_pace // 60}:{target_pace % 60:02d}/mi"
        )
    else:
        col3.metric("Target Pace", "Not specified")

    st.divider()

    with st.form(
        f"log_workout_form_{planned['planned_workout_id']}"
    ):

        actual_date = st.date_input(
            "Actual Workout Date",
            value=planned["workout_date"]
        )

        actual_distance = st.number_input(
            "Actual Distance (Miles)",
            min_value=0.01,
            value=float(planned["target_distance"]),
            step=0.1
        )

        col1, col2 = st.columns(2)

        minutes = col1.number_input(
            "Duration (Minutes)",
            min_value=0,
            value=30
        )

        seconds = col2.number_input(
            "Additional Seconds",
            min_value=0,
            max_value=59,
            value=0
        )

        heart_rate = st.number_input(
            "Average Heart Rate (BPM)",
            min_value=0,
            value=0,
            help="Enter 0 if heart rate was not recorded."
        )

        difficulty = st.slider(
            "Perceived Difficulty",
            min_value=1,
            max_value=10,
            value=5
        )

        submitted = st.form_submit_button(
            "Save Workout",
            type="primary"
        )

    if submitted:

        duration_secs = minutes * 60 + seconds

        if duration_secs <= 0:

            st.error(
                "Workout duration must be greater than zero."
            )

        else:

            connection = None

            try:

                connection = connect_mysql(password)

                log_workout(
                    connection,
                    planned["planned_workout_id"],
                    actual_date,
                    actual_distance,
                    duration_secs,
                    heart_rate if heart_rate > 0 else None,
                    difficulty
                )

            except Exception as e:

                if connection is not None:
                    connection.rollback()

                st.error(f"Unable to save workout: {e}")

            else:

                st.session_state["workout_saved"] = True

            finally:

                if connection is not None:
                    connection.close()

            if st.session_state.get("workout_saved"):
                st.rerun()

else:

    st.info("No unfinished planned workouts available.")