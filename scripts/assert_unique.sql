-- assert_unique.sql
select comment_id, count(*) as copies
from support.ai.to_classify
group by comment_id
having count(*) > 1;
