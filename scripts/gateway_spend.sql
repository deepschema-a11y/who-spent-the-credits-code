-- gateway_spend.sql
select u.usage_date,
       u.usage_metadata.ai_gateway.endpoint_name as service,
       u.identity_metadata.run_by as principal,
       u.custom_tags['team'] as team,
       sum(u.usage_quantity * p.pricing.default) as list_usd
from system.billing.usage u
join system.billing.list_prices p
  on u.sku_name = p.sku_name and u.usage_unit = p.usage_unit
 and u.usage_start_time >= p.price_start_time
 and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
where u.usage_date >= current_date - 30
  and u.usage_metadata.ai_gateway.endpoint_name is not null
group by all
order by list_usd desc;
