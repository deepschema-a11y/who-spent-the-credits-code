-- sf_credits_by_day.sql
select to_date(start_time) as day, sum(credits) as credits
from snowflake.account_usage.cortex_ai_functions_usage_history
where start_time >= dateadd('day', -90, current_timestamp)
group by 1
order by 1;
