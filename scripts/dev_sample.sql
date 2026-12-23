-- dev_sample.sql
create or replace table dev.support.comments_sample as
select * from support.raw.comments sample (500 rows);
