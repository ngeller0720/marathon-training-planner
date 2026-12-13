create database if not exists marathon_training;
use marathon_training;
create table runner(
    runner_id int not null auto_increment,
    f_name varchar(50) not null,
    l_name varchar(50) not null,
    age int not null,
    experience_level varchar(20) not null,
    cur_weekly_mileage decimal(5,2),
    longest_recent_run decimal(5,2),
    average_pace_secs int,
    primary key (runner_id),
    check (age > 0),
	check (cur_weekly_mileage >= 0),
	check (longest_recent_run >= 0),
	check (average_pace_secs > 0),
	check (experience_level in ('Beginner', 'Intermediate', 'Advanced'))
);

create table race(
    race_id int not null auto_increment,
    race_name varchar(50) not null,
    race_time time,
    race_date date not null,
    race_distance decimal(5,2) not null,
    city varchar(50),
    primary key (race_id),
    check (race_distance > 0)
);

create table training_plan(
    plan_id int not null auto_increment,
    runner_id int not null,
    race_id int not null,
    goal_time_secs int not null,
    start_date date not null,
    running_days_per_week int not null,
    primary key (plan_id),
    foreign key (runner_id) references runner(runner_id),
    foreign key (race_id) references race(race_id),
    check (goal_time_secs > 0),
	check (running_days_per_week between 1 and 7)
);

CREATE TABLE workout_type(
workout_type_id int not null ,
workout_type_name varchar(50) not null unique,
workout_type_description varchar(255),
workout_type_intensity varchar(20) not null,
primary key (workout_type_id),
check (workout_type_intensity in ('Low', 'Medium', 'High'))
);

CREATE TABLE planned_workout(
planned_workout_id int not null auto_increment,
plan_id int not null,
workout_type_id int not null,
workout_date date not null,
target_distance decimal(5,2) not null,
target_pace_secs int,
workout_instructions varchar(500),
primary key (planned_workout_id),
foreign key (plan_id) references training_plan(plan_id),
foreign key (workout_type_id) references workout_type(workout_type_id),
check (target_distance > 0),
check (target_pace_secs > 0)
);


CREATE TABLE completed_workout(
completed_workout_id int not null auto_increment,
planned_workout_id int not null unique,
actual_date date not null,
actual_distance decimal(5,2) not null,
duration_secs int not null,
avg_heart_rate int,
perceived_difficulty int,
primary key (completed_workout_id),
foreign key (planned_workout_id) references planned_workout(planned_workout_id),
check (perceived_difficulty between 1 and 10),
check (actual_distance > 0),
check (duration_secs > 0),
check (avg_heart_rate > 0)
);

show tables;