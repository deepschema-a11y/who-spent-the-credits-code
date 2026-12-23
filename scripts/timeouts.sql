-- timeouts.sql
alter warehouse ai_wh set statement_timeout_in_seconds = 3600;
alter warehouse ai_wh set auto_suspend = 60;
