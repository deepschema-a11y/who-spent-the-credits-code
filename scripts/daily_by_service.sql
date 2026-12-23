-- daily_by_service.sql
select usage_date, service_type, sum(credits_used) as credits
from snowflake.account_usage.metering_daily_history
where usage_date >= dateadd('day', -30, current_date)
group by 1, 2
order by 1, 3 desc;
