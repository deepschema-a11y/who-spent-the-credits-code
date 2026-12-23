-- tag_service_users.sql
alter user svc_claims set query_tag = 'team=claims;product=triage;env=prod';
alter user svc_routing set query_tag = 'team=routing;product=eta;env=prod';
