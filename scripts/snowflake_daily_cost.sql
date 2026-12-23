-- snowflake_daily_cost.sql
create table if not exists finops.cost.daily (
  usage_date date, platform string, service string, owner string,
  unit string, quantity number(38,6), usd number(38,4));

insert into finops.cost.daily
select to_date(start_time), 'snowflake', 'ai_functions',
       coalesce(nullif(query_tag, ''), 'untagged'), 'ai_credit',
       sum(credits), sum(credits) * 2.00
from snowflake.account_usage.cortex_ai_functions_usage_history
where to_date(start_time) = dateadd('day', -2, current_date)
group by 1, 4;
