-- expensive_queries.sql
with q as (
  select query_id, sum(credits) as credits
  from snowflake.account_usage.cortex_ai_functions_usage_history
  where start_time >= dateadd('day', -7, current_timestamp)
  group by 1)
select q.query_id, q.credits, h.user_name, h.warehouse_name,
       h.rows_produced, left(h.query_text, 200) as text_start
from q join snowflake.account_usage.query_history h using (query_id)
order by q.credits desc
limit 20;
