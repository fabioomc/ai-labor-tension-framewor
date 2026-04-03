create view if not exists vw_ai_labor_map as
select
    soc_code_base,
    occupation_title,
    macro_occupational_group,
    representative_occupation_flag,
    representative_occupation_label,
    exposure,
    ai_integration_potential,
    market_pressure,
    entry_barrier,
    economic_stakes,
    high_market_pressure_flag,
    low_market_pressure_flag,
    high_entry_barrier_flag,
    regime_quadrant,
    regime_region,
    task_displacement_pressure
from vw_framework_occupational_base
where exposure is not null
  and ai_integration_potential is not null;
