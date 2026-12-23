-- views_with_ai.sql
select table_catalog, table_schema, table_name
from snowflake.account_usage.views
where deleted is null and view_definition ilike any ('%ai_complete%', '%ai_sentiment%', '%ai_classify%', '%ai_extract%');
