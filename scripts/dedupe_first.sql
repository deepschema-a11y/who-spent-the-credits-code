-- dedupe_first.sql
with one_address as (
  select customer_id, region
  from crm.core.addresses
  qualify row_number() over (partition by customer_id order by updated_at desc) = 1)
select t.ticket_id, ai_complete('mistral-large2', 'Summarise: ' || t.body) as summary, a.region
from support.core.tickets t
join one_address a using (customer_id)
where t.created_at >= dateadd('day', -1, current_date);
