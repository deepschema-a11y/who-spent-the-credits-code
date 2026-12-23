-- sf_long_queries.sql
select query_id, user_name, warehouse_name, total_elapsed_time / 1000 as seconds
from snowflake.account_usage.query_history
where start_time >= dateadd('day', -7, current_timestamp)
order by total_elapsed_time desc
limit 20;
