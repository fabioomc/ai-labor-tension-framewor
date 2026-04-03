create view if not exists vw_integrated_pressure_technical as
select
    soc_code_base,
    occupation_title,
    macro_occupational_group,
    representative_occupation_flag,
    representative_occupation_label,
    task_displacement_pressure,
    temporal_pressure,
    market_pressure,
    entry_barrier,
    economic_stakes,
    high_market_pressure_flag,
    low_market_pressure_flag,
    high_entry_barrier_flag,
    integrated_pressure_quadrant,
    integrated_pressure_region,
    systemic_importance_flag
from vw_framework_occupational_base
where task_displacement_pressure is not null
  and temporal_pressure is not null;
