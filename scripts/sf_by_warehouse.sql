-- sf_by_warehouse.sql
select w.warehouse_name, sum(f.credits) as ai_credits
from snowflake.account_usage.cortex_ai_functions_usage_history f
join (select distinct warehouse_id, warehouse_name
      from snowflake.account_usage.warehouse_metering_history) w using (warehouse_id)
where f.start_time >= dateadd('day', -30, current_timestamp)
group by 1
order by 2 desc;
