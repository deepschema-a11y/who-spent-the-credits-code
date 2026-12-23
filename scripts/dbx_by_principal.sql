-- dbx_by_principal.sql
select u.identity_metadata.run_by as principal,
       sum(u.usage_quantity * p.pricing.default) as list_usd
from system.billing.usage u
join system.billing.list_prices p
  on u.sku_name = p.sku_name and u.usage_unit = p.usage_unit
 and u.usage_start_time >= p.price_start_time
 and (p.price_end_time is null or u.usage_start_time < p.price_end_time)
where u.billing_origin_product = 'MODEL_SERVING'
  and u.usage_date >= current_date - 30
group by 1
order by 2 desc
limit 25;
