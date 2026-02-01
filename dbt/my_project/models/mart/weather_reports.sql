{{ config(
    materialized='table'
) }}

select
    city,
    temperature,
    weather_descriptions,
    wind_speed,
    date(weather_time_local) as date
from {{ ref('stg_weather_data') }}
