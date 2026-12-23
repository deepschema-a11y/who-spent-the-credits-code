-- who_created.sql
select start_time, user_name, role_name, left(query_text, 200) as statement
from snowflake.account_usage.query_history
where query_text ilike '%create%cortex search service%'
order by start_time desc
limit 20;
