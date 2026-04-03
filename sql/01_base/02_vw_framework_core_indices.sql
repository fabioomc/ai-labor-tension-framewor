create view if not exists vw_framework_core_indices as
select
    soc_code_base,
    occupation_title,
    macro_occupational_group,
    exposure,
    ai_integration_potential,
    task_displacement_pressure,
    institutional_friction,
    temporal_pressure,
    market_pressure,
    entry_barrier,
    economic_stakes
from vw_framework_occupational_base;
