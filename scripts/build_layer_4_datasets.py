from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = ROOT / "data" / "processed"
FEATURES_DIR = ROOT / "data" / "interim" / "features"


MODULE_FILES = [
    "exposure_features.csv",
    "ai_integration_potential_features.csv",
    "market_pressure_features.csv",
    "entry_barrier_features.csv",
    "economic_stakes_features.csv",
    "task_displacement_pressure_features.csv",
    "temporal_pressure_features.csv",
]


MACRO_GROUP_MAP = {
    "11": "management",
    "13": "business_finance",
    "15": "technology_data",
    "17": "science_engineering",
    "19": "science_engineering",
    "21": "community_social_service",
    "23": "legal",
    "25": "education",
    "27": "creative",
    "29": "healthcare_practitioners",
    "31": "healthcare_support",
    "33": "protective_service",
    "35": "food_service",
    "37": "building_grounds",
    "39": "personal_care_service",
    "41": "sales_customer_service",
    "43": "administrative_clerical",
    "45": "agriculture",
    "47": "skilled_trades",
    "49": "skilled_trades",
    "51": "production_manual",
    "53": "transportation_logistics",
    "55": "military",
}


REPRESENTATIVE_PATTERNS = {
    "cashier": ["cashier"],
    "customer_service_representative": ["customer service representative"],
    "accountant": ["accountant"],
    "financial_analyst": ["financial analyst"],
    "radiologist": ["radiologist"],
    "physician": ["physician"],
    "teacher": ["teacher"],
    "truck_driver": ["truck driver"],
    "warehouse_worker": ["warehouse", "stocker"],
    "marketing_specialist": ["marketing specialist"],
    "software_developer": ["software developer"],
    "data_scientist": ["data scientist"],
    "graphic_designer": ["graphic designer"],
    "lawyer": ["lawyer"],
    "paralegal": ["paralegal"],
    "hr_specialist": ["human resources specialist", "hr specialist"],
}


def band_from_quantiles(series: pd.Series) -> pd.Series:
    valid = series.dropna()
    if valid.empty:
        return pd.Series(index=series.index, dtype="object")

    q1 = valid.quantile(1 / 3)
    q2 = valid.quantile(2 / 3)

    def classify(value):
        if pd.isna(value):
            return np.nan
        if value <= q1:
            return "low"
        if value <= q2:
            return "medium"
        return "high"

    return series.apply(classify)


def representative_label(title: str):
    if pd.isna(title):
        return np.nan
    lowered = str(title).lower()
    for label, patterns in REPRESENTATIVE_PATTERNS.items():
        if any(pattern in lowered for pattern in patterns):
            return label
    return np.nan


def region_name(x_band, y_band, x_name, y_name):
    if pd.isna(x_band) or pd.isna(y_band):
        return np.nan
    return f"{x_band}_{x_name}_{y_band}_{y_name}"

def main() -> None:
    master = pd.read_csv(PROCESSED_DIR / "occupation_master.csv")

    df = master.copy()
    for name in MODULE_FILES:
        current = pd.read_csv(FEATURES_DIR / name)
        extra_cols = [column for column in current.columns if column != "soc_code_base" and column not in df.columns]
        df = df.merge(current[["soc_code_base", *extra_cols]], on="soc_code_base", how="left")

    df["macro_occupational_group"] = (
        df["soc_code_base"].astype(str).str[:2].map(MACRO_GROUP_MAP).fillna("other")
    )
    df["representative_occupation_label"] = df["occupation_title"].apply(representative_label)
    df["representative_occupation_flag"] = df["representative_occupation_label"].notna().astype(int)

    core_band_cols = [
        "exposure",
        "ai_integration_potential",
        "institutional_friction",
        "market_pressure",
        "entry_barrier",
        "economic_stakes",
        "task_displacement_pressure",
        "temporal_pressure",
    ]
    for column in core_band_cols:
        df[f"{column}_band"] = band_from_quantiles(df[column])

    exp_med = df["exposure"].dropna().median()
    ai_med = df["ai_integration_potential"].dropna().median()
    fric_med = df["institutional_friction"].dropna().median()
    tdp_med = df["task_displacement_pressure"].dropna().median()
    tp_med = df["temporal_pressure"].dropna().median()

    def ai_regime_quadrant(row):
        if pd.isna(row["exposure"]) or pd.isna(row["ai_integration_potential"]):
            return np.nan
        high_exp = row["exposure"] >= exp_med
        high_ai = row["ai_integration_potential"] >= ai_med
        if high_exp and not high_ai:
            return "displacement_risk"
        if high_exp and high_ai:
            return "augmented_occupations"
        if (not high_exp) and (not high_ai):
            return "stable_occupations"
        return "human_advantage_occupations"

    def temporal_quadrant(row):
        if pd.isna(row["exposure"]) or pd.isna(row["institutional_friction"]):
            return np.nan
        high_exp = row["exposure"] >= exp_med
        high_fric = row["institutional_friction"] >= fric_med
        if high_exp and not high_fric:
            return "fast_disruption"
        if high_exp and high_fric:
            return "constrained_disruption"
        if (not high_exp) and (not high_fric):
            return "low_relevance"
        return "protected_stability"

    def integrated_quadrant(row):
        if pd.isna(row["task_displacement_pressure"]) or pd.isna(row["temporal_pressure"]):
            return np.nan
        high_tdp = row["task_displacement_pressure"] >= tdp_med
        high_tp = row["temporal_pressure"] >= tp_med
        if high_tdp and high_tp:
            return "accelerated_displacement"
        if high_tdp and not high_tp:
            return "latent_displacement"
        if (not high_tdp) and high_tp:
            return "rapid_reorganization"
        return "buffered_stability"

    df["regime_quadrant"] = df.apply(ai_regime_quadrant, axis=1)
    df["temporal_map_quadrant"] = df.apply(temporal_quadrant, axis=1)
    df["integrated_pressure_quadrant"] = df.apply(integrated_quadrant, axis=1)
    df["primary_map_quadrant_combination"] = df.apply(
        lambda row: (
            np.nan
            if pd.isna(row["regime_quadrant"]) or pd.isna(row["temporal_map_quadrant"])
            else f"{row['regime_quadrant']}__{row['temporal_map_quadrant']}"
        ),
        axis=1,
    )

    df["regime_region"] = df.apply(
        lambda row: region_name(row["exposure_band"], row["ai_integration_potential_band"], "exposure", "ai_integration"),
        axis=1,
    )
    df["temporal_map_region"] = df.apply(
        lambda row: region_name(
            row["exposure_band"], row["institutional_friction_band"], "exposure", "institutional_friction"
        ),
        axis=1,
    )
    df["integrated_pressure_region"] = df.apply(
        lambda row: region_name(
            row["task_displacement_pressure_band"], row["temporal_pressure_band"], "task_displacement", "temporal_pressure"
        ),
        axis=1,
    )

    df["high_market_pressure_flag"] = (df["market_pressure_band"] == "high").astype(int)
    df["low_market_pressure_flag"] = (df["market_pressure_band"] == "low").astype(int)
    df["high_entry_barrier_flag"] = (df["entry_barrier_band"] == "high").astype(int)
    df["systemic_importance_flag"] = (df["economic_stakes_band"] == "high").astype(int)

    base_cols = [
        "soc_code_base",
        "occupation_title",
        "macro_occupational_group",
        "representative_occupation_flag",
        "representative_occupation_label",
        "exposure",
        "ai_integration_potential",
        "market_pressure",
        "entry_barrier",
        "economic_stakes",
        "task_displacement_pressure",
        "temporal_pressure",
        "institutional_friction",
        "exposure_band",
        "ai_integration_potential_band",
        "institutional_friction_band",
        "market_pressure_band",
        "entry_barrier_band",
        "economic_stakes_band",
        "task_displacement_pressure_band",
        "temporal_pressure_band",
        "regime_quadrant",
        "regime_region",
        "temporal_map_quadrant",
        "temporal_map_region",
        "primary_map_quadrant_combination",
        "integrated_pressure_quadrant",
        "integrated_pressure_region",
        "high_market_pressure_flag",
        "low_market_pressure_flag",
        "high_entry_barrier_flag",
        "systemic_importance_flag",
    ]

    base_df = df[base_cols].copy()
    base_df.to_csv(PROCESSED_DIR / "framework_occupational_base.csv", index=False)

    ai_map_cols = [
        "soc_code_base",
        "occupation_title",
        "macro_occupational_group",
        "representative_occupation_flag",
        "representative_occupation_label",
        "exposure",
        "ai_integration_potential",
        "task_displacement_pressure",
        "market_pressure",
        "entry_barrier",
        "economic_stakes",
        "high_market_pressure_flag",
        "low_market_pressure_flag",
        "high_entry_barrier_flag",
        "regime_quadrant",
        "regime_region",
    ]
    temporal_cols = [
        "soc_code_base",
        "occupation_title",
        "macro_occupational_group",
        "representative_occupation_flag",
        "representative_occupation_label",
        "exposure",
        "institutional_friction",
        "temporal_pressure",
        "market_pressure",
        "entry_barrier",
        "economic_stakes",
        "high_market_pressure_flag",
        "low_market_pressure_flag",
        "high_entry_barrier_flag",
        "temporal_map_quadrant",
        "temporal_map_region",
    ]
    integrated_cols = [
        "soc_code_base",
        "occupation_title",
        "macro_occupational_group",
        "representative_occupation_flag",
        "representative_occupation_label",
        "task_displacement_pressure",
        "temporal_pressure",
        "market_pressure",
        "entry_barrier",
        "economic_stakes",
        "high_market_pressure_flag",
        "low_market_pressure_flag",
        "high_entry_barrier_flag",
        "integrated_pressure_quadrant",
        "integrated_pressure_region",
        "systemic_importance_flag",
    ]

    df.dropna(subset=["exposure", "ai_integration_potential"])[ai_map_cols].to_csv(
        PROCESSED_DIR / "ai_labor_map_dataset.csv", index=False
    )
    df.dropna(subset=["exposure", "institutional_friction"])[temporal_cols].to_csv(
        PROCESSED_DIR / "temporal_pressure_map_dataset.csv", index=False
    )
    df.dropna(subset=["task_displacement_pressure", "temporal_pressure"])[integrated_cols].to_csv(
        PROCESSED_DIR / "integrated_pressure_map_dataset.csv", index=False
    )

    print(f"Created: {PROCESSED_DIR / 'framework_occupational_base.csv'}")
    print(f"Created: {PROCESSED_DIR / 'ai_labor_map_dataset.csv'}")
    print(f"Created: {PROCESSED_DIR / 'temporal_pressure_map_dataset.csv'}")
    print(f"Created: {PROCESSED_DIR / 'integrated_pressure_map_dataset.csv'}")


if __name__ == "__main__":
    main()
