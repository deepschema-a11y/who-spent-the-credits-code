-- finops_access.sql
create role if not exists finops_reader;
grant usage on database finops to role finops_reader;
grant usage on schema finops.cost to role finops_reader;
grant select on all tables in schema finops.cost to role finops_reader;
grant select on future tables in schema finops.cost to role finops_reader;
