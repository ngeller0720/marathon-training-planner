import mysql.connector
from getpass import getpass
import firebase_admin
from firebase_admin import credentials, firestore
from google.cloud.firestore_v1.base_query import FieldFilter

def connect_mysql(password=None):
    if password is None:
        password = getpass("MySQL password: ")

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="marathon_app",
        password=password,
        database="marathon_training"
    )
    return connection

def connect_firestore():
    if not firebase_admin._apps:
        cred = credentials.Certificate("firebase_credentials.json")
        firebase_admin.initialize_app(cred)

    return firestore.client()

def get_runners(connection):
    cursor = connection.cursor(dictionary=True)
    cursor.execute("select * from runner")
    runners = cursor.fetchall()
    cursor.close()
    return runners


def get_workout_performance(connection, runner_id):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select *
        from workout_performance_summary
        where runner_id = %s
    """, (runner_id,))

    results = cursor.fetchall()
    cursor.close()
    return results

def get_workout_splits(db, completed_workout_id):
    document = db.collection("workout_splits").document(
        str(completed_workout_id)
    ).get()

    if document.exists:
        return document.to_dict()["splits"]

    return []      
def get_recent_journal(db, runner_id):
    documents = db.collection("training_journal") \
        .where(filter=FieldFilter("runner_id", "==", runner_id)) \
        .order_by("journal_date", direction="DESCENDING") \
        .limit(3).stream()

    return [doc.to_dict() for doc in documents]

def get_weekly_summary(connection, runner_id):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select *
        from weekly_training_summary
        where runner_id = %s
        order by week_start
    """, (runner_id,))

    results = cursor.fetchall()
    cursor.close()
    return results
def get_uncompleted_workouts(connection, runner_id):
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select pw.planned_workout_id,
            pw.workout_date,
            wt.workout_type_name,
            pw.target_distance,
            pw.target_pace_secs
        from planned_workout pw
        join training_plan tp
            on pw.plan_id = tp.plan_id
        join workout_type wt
            on pw.workout_type_id = wt.workout_type_id
        left join completed_workout cw
            on pw.planned_workout_id = cw.planned_workout_id
        where tp.runner_id = %s
            and cw.completed_workout_id is null
        order by pw.workout_date
    """, (runner_id,))

    results = cursor.fetchall()
    cursor.close()
    return results

def log_workout(connection, planned_workout_id,
                actual_date, actual_distance,
                duration_secs, avg_heart_rate,
                perceived_difficulty):

    cursor = connection.cursor()

    cursor.execute("""
        insert into completed_workout
        (planned_workout_id, actual_date,
        actual_distance, duration_secs,
        avg_heart_rate, perceived_difficulty)
        values (%s, %s, %s, %s, %s, %s)
    """, (
        planned_workout_id,
        actual_date,
        actual_distance,
        duration_secs,
        avg_heart_rate,
        perceived_difficulty
    ))

    connection.commit()
    cursor.close()
def update_planned_workout(connection, planned_workout_id,
                           workout_type_id, workout_date,
                           target_distance, target_pace_secs,
                           workout_instructions):

    cursor = connection.cursor()

    cursor.execute("""
        update planned_workout
        set workout_type_id = %s,
            workout_date = %s,
            target_distance = %s,
            target_pace_secs = %s,
            workout_instructions = %s
        where planned_workout_id = %s
            and planned_workout_id not in (
                select planned_workout_id
                from completed_workout
            )
    """, (
        workout_type_id,
        workout_date,
        target_distance,
        target_pace_secs,
        workout_instructions,
        planned_workout_id
    ))

    affected = cursor.rowcount
    connection.commit()
    cursor.close()
    return affected

def get_training_plans(connection, runner_id):

    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select tp.*, r.race_name, r.race_date,
            r.race_distance, r.city,
            tp.goal_time_secs / r.race_distance as goal_pace
        from training_plan tp
        join race r
            on tp.race_id = r.race_id
        where tp.runner_id = %s
        order by r.race_date
    """, (runner_id,))

    results = cursor.fetchall()
    cursor.close()
    return results

def get_planned_workouts(connection, plan_id):

    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select pw.*, wt.workout_type_name,
            case
                when cw.completed_workout_id is null
                    then 'Incomplete'
                else 'Completed'
            end as status
        from planned_workout pw
        join workout_type wt
            on pw.workout_type_id = wt.workout_type_id
        left join completed_workout cw
            on pw.planned_workout_id = cw.planned_workout_id
        where pw.plan_id = %s
        order by pw.workout_date
    """, (plan_id,))

    results = cursor.fetchall()
    cursor.close()
    return results


def get_workout_types(connection):

    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select *
        from workout_type
        order by workout_type_id
    """)

    results = cursor.fetchall()
    cursor.close()
    return results


def delete_planned_workout(connection, planned_workout_id):

    cursor = connection.cursor()

    cursor.execute("""
        delete from planned_workout
        where planned_workout_id = %s
            and planned_workout_id not in (
                select planned_workout_id
                from completed_workout
            )
    """, (planned_workout_id,))

    affected = cursor.rowcount
    connection.commit()
    cursor.close()
    return affected

def add_planned_workout(connection, plan_id,
                        workout_type_id, workout_date,
                        target_distance, target_pace_secs,
                        workout_instructions):

    cursor = connection.cursor()

    cursor.execute("""
        insert into planned_workout
        (plan_id, workout_type_id, workout_date,
        target_distance, target_pace_secs,
        workout_instructions)
        values (%s, %s, %s, %s, %s, %s)
    """, (
        plan_id,
        workout_type_id,
        workout_date,
        target_distance,
        target_pace_secs,
        workout_instructions
    ))

    connection.commit()
    cursor.close()


def save_journal_entry(db, completed_workout_id,
                       runner_id, journal_date,
                       fatigue, soreness, sleep_hours,
                       notes):

    db.collection("training_journal").document(
        str(completed_workout_id)
    ).set({
        "completed_workout_id": completed_workout_id,
        "runner_id": runner_id,
        "journal_date": journal_date,
        "fatigue": fatigue,
        "soreness": soreness,
        "sleep_hours": sleep_hours,
        "notes": notes
    }, merge=True)

    
def get_journal_entry(db, completed_workout_id):

    document = db.collection("training_journal").document(
        str(completed_workout_id)
    ).get()

    if document.exists:
        return document.to_dict()

    return {}

def get_runner_profile(connection, runner_id):

    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        select *
        from runner
        where runner_id = %s
    """, (runner_id,))

    result = cursor.fetchone()
    cursor.close()
    return result

def save_generated_workouts(connection, plan_id, workouts):

    cursor = connection.cursor()

    cursor.execute("""
        select workout_date
        from planned_workout
        where plan_id = %s
    """, (plan_id,))

    existing_dates = {
        row[0] for row in cursor.fetchall()
    }

    values = []

    for workout in workouts:

        if workout["workout_date"] in existing_dates:
            continue

        values.append((
            plan_id,
            workout["workout_type_id"],
            workout["workout_date"],
            workout["target_distance"],
            workout["target_pace_secs"],
            workout["workout_instructions"]
        ))

        existing_dates.add(workout["workout_date"])

    if values:

        cursor.executemany("""
            insert into planned_workout
            (plan_id, workout_type_id, workout_date,
            target_distance, target_pace_secs,
            workout_instructions)
            values (%s, %s, %s, %s, %s, %s)
        """, values)

    connection.commit()
    cursor.close()

    return len(values)



if __name__ == "__main__":
    connection = connect_mysql()
    db = connect_firestore()

    print(get_runners(connection))
    print(get_workout_performance(connection, 3))
    print(get_workout_splits(db, 8))
    print(get_recent_journal(db, 3))

    connection.close()



