-- ai_warehouse.sql
create warehouse if not exists ai_wh
  warehouse_size = xsmall
  auto_suspend = 60
  auto_resume = true
  statement_timeout_in_seconds = 3600
  initially_suspended = true;
