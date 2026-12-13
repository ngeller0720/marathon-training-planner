from datetime import date, timedelta
def calculate_weekly_mileage(starting_mileage, total_weeks):

    weekly_mileage = []
    current_mileage = float(starting_mileage)

    for week in range(total_weeks):

        if week == total_weeks - 1:
            mileage = current_mileage * 0.50

        elif week == total_weeks - 2:
            mileage = current_mileage * 0.75

        elif (week + 1) % 4 == 0:
            mileage = current_mileage * 0.80

        else:
            mileage = current_mileage
            current_mileage *= 1.05

        weekly_mileage.append(round(mileage, 2))

    return weekly_mileage

def distribute_workouts(weekly_mileage, running_days,
                        experience_level):

    schedules = {
        1: [6],
        2: [2, 6],
        3: [0, 3, 6],
        4: [0, 2, 4, 6],
        5: [0, 1, 3, 4, 6],
        6: [0, 1, 2, 3, 4, 6],
        7: [0, 1, 2, 3, 4, 5, 6]
    }

    days = schedules[running_days]

    workouts = []

    if running_days == 1:
        long_distance = weekly_mileage
        regular_distance = 0

    else:
        long_distance = weekly_mileage * 0.30

        regular_distance = (
            weekly_mileage - long_distance
        ) / (running_days - 1)

    for i, day in enumerate(days):

        if i == len(days) - 1:
            workout_type = "Long Run"
            distance = long_distance

        elif i == 1 and running_days >= 3 and \
                experience_level != "Beginner":

            workout_type = "Tempo Run"
            distance = regular_distance

        else:
            workout_type = "Easy Run"
            distance = regular_distance

        workouts.append({
            "day": day,
            "workout_type": workout_type,
            "target_distance": round(distance, 2)
        })

    return workouts

def calculate_target_pace(workout_type,
                          average_pace, goal_pace):

    if workout_type == "Easy Run":
        return max(average_pace, goal_pace + 60)

    elif workout_type == "Long Run":
        return max(average_pace, goal_pace + 45)

    elif workout_type == "Tempo Run":
        return max(goal_pace, average_pace - 30)

    return average_pace

def generate_training_plan(runner, plan):

    start_date = max(plan["start_date"], date.today())
    race_date = plan["race_date"]

    total_days = (race_date - start_date).days
    total_weeks = total_days // 7

    if total_weeks < 1:
        return []

    starting_mileage = float(
        runner["cur_weekly_mileage"] or 0
    )

    longest_run = float(
        runner["longest_recent_run"] or 0
    )

    if starting_mileage <= 0 or longest_run <= 0:
        return []

    running_days = plan["running_days_per_week"]
    experience = runner["experience_level"]

    goal_pace = round(
        plan["goal_time_secs"] /
        float(plan["race_distance"])
    )

    average_pace = (
        runner["average_pace_secs"] or goal_pace + 90
    )

    weekly_targets = calculate_weekly_mileage(
        starting_mileage, total_weeks
    )

    generated_workouts = []

    for week, mileage in enumerate(weekly_targets):

        week_start = start_date + timedelta(weeks=week)

        workouts = distribute_workouts(
            mileage, running_days, experience
        )

        for workout in workouts:

            workout_date = week_start + timedelta(
                days=workout["day"]
            )

            if workout_date >= race_date:
                continue

            workout_type = workout["workout_type"]
            distance = workout["target_distance"]

            if workout_type == "Long Run":

                distance = min(
                    distance,
                    longest_run * (1.05 ** week),
                    20
                )

            if distance <= 0:
                continue

            pace = calculate_target_pace(
                workout_type,
                average_pace,
                goal_pace
            )

            generated_workouts.append({
                "week": week + 1,
                "workout_date": workout_date,
                "workout_type": workout_type,
                "target_distance": round(distance, 2),
                "target_pace_secs": int(pace),
                "workout_instructions":
                    f"Week {week + 1} - {workout_type}"
            })

    return generated_workouts

if __name__ == "__main__":

    runner = {
        "cur_weekly_mileage": 20,
        "longest_recent_run": 7.3,
        "experience_level": "Intermediate",
        "average_pace_secs": 540
    }

    plan = {
        "start_date": date.today(),
        "race_date": date.today() + timedelta(weeks=12),
        "race_distance": 26.2,
        "goal_time_secs": 12600,
        "running_days_per_week": 4
    }

    workouts = generate_training_plan(runner, plan)

    for workout in workouts:
        print(workout)

    print("Total Workouts:", len(workouts))