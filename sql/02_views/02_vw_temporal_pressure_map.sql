create view if not exists vw_temporal_pressure_map as
select
    soc_code_base,
    occupation_title,
    macro_occupational_group,
    representative_occupation_flag,
    representative_occupation_label,
    exposure,
    institutional_friction,
    temporal_pressure,
    market_pressure,
    entry_barrier,
    economic_stakes,
    high_market_pressure_flag,
    low_market_pressure_flag,
    high_entry_barrier_flag,
    temporal_map_quadrant,
    temporal_map_region
from vw_framework_occupational_base
where exposure is not null
  and institutional_friction is not null;
