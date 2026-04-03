create view if not exists vw_systemic_priority as
select
    soc_code_base,
    occupation_title,
    macro_occupational_group,
    economic_stakes,
    task_displacement_pressure,
    temporal_pressure,
    market_pressure,
    entry_barrier,
    high_market_pressure_flag,
    low_market_pressure_flag,
    high_entry_barrier_flag,
    systemic_importance_flag,
    regime_quadrant,
    temporal_map_quadrant,
    primary_map_quadrant_combination
from vw_framework_occupational_base
where economic_stakes is not null;
