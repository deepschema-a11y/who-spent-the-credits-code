-- only_new.sql
insert into claims.ai.note_labels (note_id, label, created_at)
select n.note_id,
       ai_classify(n.note_text, ['damaged', 'late', 'lost', 'other']):labels[0]::string,
       current_timestamp
from claims.core.notes n
left join claims.ai.note_labels l on l.note_id = n.note_id
where l.note_id is null;
