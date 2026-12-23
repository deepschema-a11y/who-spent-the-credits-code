-- drill.sql
-- temporarily lower a development timeout, run a slow query, confirm it stops
alter warehouse dev_wh set statement_timeout_in_seconds = 5;
-- run the test query here, then restore
alter warehouse dev_wh set statement_timeout_in_seconds = 3600;
