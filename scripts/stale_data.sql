-- stale_data.sql
select max(usage_date) as latest,
       datediff('day', max(usage_date), current_date) as days_behind
from finops.cost.daily_cost
having datediff('day', max(usage_date), current_date) > 2;
