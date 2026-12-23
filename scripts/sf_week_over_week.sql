-- sf_week_over_week.sql
select user_id,
  sum(iff(start_time >= dateadd('day', -7, current_timestamp), credits, 0)) as this_week,
  sum(iff(start_time < dateadd('day', -7, current_timestamp), credits, 0)) as last_week
from snowflake.account_usage.cortex_ai_functions_usage_history
where start_time >= dateadd('day', -14, current_timestamp)
group by 1
order by this_week - last_week desc;
