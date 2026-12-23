-- estimate_tokens.sql
select sum(ai_count_tokens('ai_complete', 'mistral-large2', note_text)) as input_tokens
from staging.claims.notes_to_classify;
