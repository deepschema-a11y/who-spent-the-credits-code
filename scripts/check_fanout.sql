-- check_fanout.sql
select count(*) as rows_total, count(distinct note_id) as notes
from staging.claims.notes_to_classify;
