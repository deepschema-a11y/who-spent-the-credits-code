-- incremental_classify.sql
create stream if not exists support.ai.comments_stream
  on table support.raw.comments append_only = true;

create task if not exists support.ai.classify_new
  warehouse = ai_wh
  schedule = '60 minute'
  when system$stream_has_data('support.ai.comments_stream')
as
  insert into support.ai.comment_labels (comment_id, label, processed_at)
  select comment_id,
         ai_classify(body, ['damage','delay','billing','other']):labels[0]::string,
         current_timestamp()
  from support.ai.comments_stream
  where metadata$action = 'INSERT';
