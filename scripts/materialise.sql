-- materialise.sql
create or replace task support.ai.score_comments
  warehouse = ai_wh
  schedule = 'using cron 0 5 * * * UTC'
as
insert into support.ai.comment_scores
select c.comment_id, ai_sentiment(c.body), current_timestamp
from support.core.comments c
left join support.ai.comment_scores s on s.comment_id = c.comment_id
where s.comment_id is null;
