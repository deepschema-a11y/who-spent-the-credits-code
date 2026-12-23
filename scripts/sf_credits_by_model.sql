-- sf_credits_by_model.sql
select model_name, function_name, sum(credits) as credits
from snowflake.account_usage.cortex_ai_functions_usage_history
where start_time >= dateadd('day', -30, current_timestamp)
group by 1, 2
order by credits desc;
