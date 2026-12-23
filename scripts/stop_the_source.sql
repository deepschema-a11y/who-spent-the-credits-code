-- stop_the_source.sql
alter task support.ai.score_comments suspend;
alter warehouse ai_wh suspend;
-- cancel a specific running statement
select system$cancel_query('<query_id>');
