-- sample_first.sql
create or replace view dev.claims.notes_sample as
select * from prod.claims.notes sample (500 rows);
