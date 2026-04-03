create view if not exists vw_labor_market_adjustment as
select
    soc_code_base,
    occupation_title,
    macro_occupational_group,
    task_displacement_pressure,
    temporal_pressure,
    market_pressure,
    entry_barrier,
    economic_stakes,
    high_market_pressure_flag,
    low_market_pressure_flag,
    high_entry_barrier_flag,
    task_displacement_pressure_band,
    temporal_pressure_band,
    market_pressure_band,
    entry_barrier_band
from vw_framework_occupational_base
where market_pressure is not null
  and entry_barrier is not null;
