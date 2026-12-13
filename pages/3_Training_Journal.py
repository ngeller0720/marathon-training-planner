import streamlit as st
from datetime import datetime, timezone

from database import (
    connect_mysql,
    connect_firestore,
    get_workout_performance,
    get_recent_journal,
    get_journal_entry,
    save_journal_entry
)

st.set_page_config(
    page_title="Training Journal",
    layout="wide"
)

st.title("Training Journal")
st.write("Record recovery, fatigue and training feedback.")

if "runner_id" not in st.session_state:
    st.warning("Select a runner on the dashboard first.")
    st.stop()

runner_id = st.session_state["runner_id"]
password = st.session_state["mysql_password"]
selected_runner = st.session_state["selected_runner"]

st.subheader(selected_runner)

connection = connect_mysql(password)

workouts = get_workout_performance(
    connection, runner_id
)

connection.close()

db = connect_firestore()

if st.session_state.pop("journal_saved", False):
    st.success("Journal entry saved.")

st.subheader("Record Training Feedback")

if workouts:

    workout_options = {
        f"{w['actual_date']} - "
        f"{w['workout_type_name']} - "
        f"{w['actual_distance']} mi "
        f"(ID: {w['completed_workout_id']})": w
        for w in workouts
        if w["completed_workout_id"] is not None
    }

    if not workout_options:
        st.info("No completed workouts available.")
        st.stop()

    selected = st.selectbox(
        "Select Completed Workout",
        list(workout_options.keys())
    )

    workout = workout_options[selected]

    completed_workout_id = int(
        workout["completed_workout_id"]
    )

    existing = get_journal_entry(
        db, completed_workout_id
    )

    with st.form(
        f"journal_{completed_workout_id}"
    ):

        fatigue = st.slider(
            "Fatigue Level",
            min_value=1,
            max_value=10,
            value=int(existing.get("fatigue", 5))
        )

        soreness = st.slider(
            "Muscle Soreness",
            min_value=1,
            max_value=10,
            value=int(existing.get("soreness", 5))
        )

        sleep_hours = st.number_input(
            "Hours of Sleep",
            min_value=0.0,
            max_value=24.0,
            value=float(existing.get("sleep_hours", 8)),
            step=0.5
        )

        notes = st.text_area(
            "Workout Notes",
            value=existing.get("notes", "")
        )

        submitted = st.form_submit_button(
            "Save Journal Entry",
            type="primary"
        )

    if submitted:

        try:

            save_journal_entry(
                db,
                completed_workout_id,
                runner_id,
                datetime.now(timezone.utc),
                fatigue,
                soreness,
                sleep_hours,
                notes
            )

            st.session_state["journal_saved"] = True
            st.rerun()

        except Exception as e:

            st.error(f"Unable to save journal: {e}")

else:

    st.info("No completed workouts available.")

st.divider()
st.subheader("Recent Journal Entries")

journals = get_recent_journal(db, runner_id)

if journals:

    for journal in journals:

        with st.container(border=True):

            st.write(
                f"Workout ID: "
                f"{journal['completed_workout_id']}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Fatigue",
                f"{journal.get('fatigue', 'N/A')}/10"
            )

            col2.metric(
                "Soreness",
                f"{journal.get('soreness', 'N/A')}/10"
            )

            col3.metric(
                "Sleep",
                f"{journal.get('sleep_hours', 'N/A')} hrs"
            )

            st.write(journal.get("notes", ""))

else:

    st.info("No journal entries available.")