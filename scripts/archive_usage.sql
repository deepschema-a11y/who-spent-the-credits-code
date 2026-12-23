-- archive_usage.sql
insert into finops.cost.ai_usage_archive
select *
from snowflake.account_usage.cortex_ai_functions_usage_history h
where h.start_time >= dateadd('day', -3, current_date)
  and h.start_time <  current_date
  and not exists (select 1 from finops.cost.ai_usage_archive a
                  where a.query_id = h.query_id and a.start_time = h.start_time
                    and a.function_name = h.function_name
                    and a.model_name is not distinct from h.model_name);
