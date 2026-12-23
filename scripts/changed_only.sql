-- changed_only.sql
select c.comment_id, c.body
from support.raw.comments c
left join support.ai.comment_labels l
  on l.comment_id = c.comment_id and l.body_hash = sha2(c.body)
where l.comment_id is null;
