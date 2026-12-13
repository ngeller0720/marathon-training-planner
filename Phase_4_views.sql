use marathon_training;

create or replace view weekly_training_summary as
select
    r.runner_id,
    r.f_name,
    r.l_name,
    tp.plan_id,
    date_sub(pw.workout_date,
        interval weekday(pw.workout_date) day) as week_start,
    sum(pw.target_distance) as planned_mileage,
    coalesce(sum(cw.actual_distance), 0) as actual_mileage,
    count(pw.planned_workout_id) as planned_workouts,
    count(cw.completed_workout_id) as completed_workouts,
    round(count(cw.completed_workout_id) /
        count(pw.planned_workout_id) * 100, 2)
        as completion_percentage
from runner r
join training_plan tp
    on r.runner_id = tp.runner_id
join planned_workout pw
    on tp.plan_id = pw.plan_id
left join completed_workout cw
    on pw.planned_workout_id = cw.planned_workout_id
group by r.runner_id, r.f_name, r.l_name,
    tp.plan_id, week_start;
    
CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `workout_performance_summary` AS select `r`.`runner_id` AS `runner_id`,`r`.`f_name` AS `f_name`,`r`.`l_name` AS `l_name`,`tp`.`plan_id` AS `plan_id`,`pw`.`planned_workout_id` AS `planned_workout_id`,`cw`.`completed_workout_id` AS `completed_workout_id`,`wt`.`workout_type_name` AS `workout_type_name`,`pw`.`workout_date` AS `workout_date`,`cw`.`actual_date` AS `actual_date`,`pw`.`target_distance` AS `target_distance`,`cw`.`actual_distance` AS `actual_distance`,(`cw`.`actual_distance` - `pw`.`target_distance`) AS `distance_difference`,`pw`.`target_pace_secs` AS `target_pace_secs`,round((`cw`.`duration_secs` / `cw`.`actual_distance`),2) AS `actual_pace`,round(((`cw`.`duration_secs` / `cw`.`actual_distance`) - `pw`.`target_pace_secs`),2) AS `pace_difference`,`cw`.`duration_secs` AS `duration_secs`,`cw`.`avg_heart_rate` AS `avg_heart_rate`,`cw`.`perceived_difficulty` AS `perceived_difficulty` from ((((`runner` `r` join `training_plan` `tp` on((`r`.`runner_id` = `tp`.`runner_id`))) join `planned_workout` `pw` on((`tp`.`plan_id` = `pw`.`plan_id`))) join `completed_workout` `cw` on((`pw`.`planned_workout_id` = `cw`.`planned_workout_id`))) join `workout_type` `wt` on((`pw`.`workout_type_id` = `wt`.`workout_type_id`)));
    
create or replace view workout_performance_summary as
select
    r.runner_id,
    r.f_name,
    r.l_name,
    tp.plan_id,
    pw.planned_workout_id,
    cw.completed_workout_id,
    wt.workout_type_name,
    pw.workout_date,
    cw.actual_date,
    pw.target_distance,
    cw.actual_distance,
    cw.actual_distance - pw.target_distance as distance_difference,
    pw.target_pace_secs,
    round(cw.duration_secs / cw.actual_distance, 2) as actual_pace,
    round(cw.duration_secs / cw.actual_distance
        - pw.target_pace_secs, 2) as pace_difference,
    cw.duration_secs,
    cw.avg_heart_rate,
    cw.perceived_difficulty
from runner r
join training_plan tp
    on r.runner_id = tp.runner_id
join planned_workout pw
    on tp.plan_id = pw.plan_id
join completed_workout cw
    on pw.planned_workout_id = cw.planned_workout_id
join workout_type wt
    on pw.workout_type_id = wt.workout_type_id;
    
 -- updates
 insert into completed_workout
(planned_workout_id, actual_date, actual_distance,
duration_secs, avg_heart_rate, perceived_difficulty)
values
(5, '2026-11-25', 1.6, 960, 148, 5);
    
update completed_workout
set actual_distance = 1.8,
    duration_secs = 1020
where planned_workout_id = 5;

delete from completed_workout
where planned_workout_id = 5;

use marathon_training;

select completed_workout_id, runner_id,
    actual_date, workout_type_name,
    actual_distance, perceived_difficulty
from workout_performance_summary
order by runner_id, actual_date;


select user(), current_user(), @@port;
create user 'marathon_app'@'localhost'
identified by 'YOUR_NEW_PASSWORD';

grant select, insert, update, delete
on marathon_training.*
to 'marathon_app'@'localhost';

use marathon_training;

show full tables where Table_type = 'VIEW';
describe workout_performance_summary;
describe weekly_training_summary;
