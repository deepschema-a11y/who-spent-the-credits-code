-- hourly_hot.sql
select date_trunc('hour', start_time) as hour, user_id, query_id,
       sum(credits) as credits
from snowflake.account_usage.cortex_ai_functions_usage_history
where start_time >= dateadd('hour', -24, current_timestamp)
group by 1, 2, 3
having sum(credits) > 5
order by credits desc;
