{{ config(materialized='table', unique_key='id') }}

with src as (
  select id, fetched_at, payload
  from {{ source('dev','raw_weather_data') }}
)

select
  id,
  jsonb_extract_path_text(payload::jsonb, 'location', 'name') as city,
  (jsonb_extract_path_text(payload::jsonb, 'current', 'temperature'))::numeric as temperature,
  jsonb_extract_path_text(payload::jsonb, 'current', 'weather_descriptions', '0') as weather_description,
  (jsonb_extract_path_text(payload::jsonb, 'current', 'wind_speed'))::numeric as wind_speed,
  (jsonb_extract_path_text(payload::jsonb, 'location', 'localtime'))::timestamp as weather_time_local,
  (fetched_at + ((jsonb_extract_path_text(payload::jsonb, 'location', 'utc_offset')) || ' hours')::interval) as fetched_at_local,
  payload as raw_payload
from src