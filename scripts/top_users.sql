-- top_users.sql
select u.name as user_name, f.function_name, f.model_name,
       sum(f.credits) as credits, count(distinct f.query_id) as queries
from snowflake.account_usage.cortex_ai_functions_usage_history f
join snowflake.account_usage.users u on u.user_id = f.user_id
where f.start_time >= dateadd('day', -30, current_timestamp)
group by 1, 2, 3
order by credits desc
limit 25;
