-- sf_by_tag.sql
select coalesce(nullif(query_tag, ''), 'untagged') as tag, sum(credits) as credits,
       ratio_to_report(sum(credits)) over () as share
from snowflake.account_usage.cortex_ai_functions_usage_history
where start_time >= dateadd('day', -30, current_timestamp)
group by 1
order by credits desc;
