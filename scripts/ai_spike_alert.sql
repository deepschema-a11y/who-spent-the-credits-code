-- ai_spike_alert.sql
create or replace alert finops.cost.ai_spike
  warehouse = finops_wh
  schedule = '60 minute'
  if (exists (
    select 1 from snowflake.account_usage.cortex_ai_functions_usage_history
    where start_time >= dateadd('hour', -3, current_timestamp)
    group by user_id
    having sum(credits) > 50))
  then call system$send_email('finops_email', 'data-platform@example.com',
    'AI spend spike', 'A user exceeded 50 AI credits in three hours.');

alter alert finops.cost.ai_spike resume;
