# 1. IMPORT MODULES

from src.data_loader import load_data

from src.data_cleaning import (
    clean_column_names,
    remove_duplicates,
    check_missing_values,
    clean_fatality_column,
    clean_year_column,
    clean_age_column,
    remove_unnecessary_columns,
    classify_diving_activity
)

from src.analysis import (
    explore_data,
    analyze_attacks_by_country,
    analyze_attacks_by_activity,
    analyze_fatalities,
    inspect_years,
    compare_fatalities_by_diving_category
)


# ==========================================
# 2. LOAD DATA
# ==========================================

df = load_data()


# ==========================================
# 3. CLEAN COLUMN NAMES
# ==========================================

df = clean_column_names(df)


# ==========================================
# 4. INSPECT UNNAMED COLUMNS
# ==========================================

print("\n--- UNNAMED COLUMNS ---")

print(
    df[["unnamed:_21", "unnamed:_22"]]
    .dropna(how="all")
)


# ==========================================
# 5. REMOVE DUPLICATES
# ==========================================

df = remove_duplicates(df)


# ==========================================
# 6. CLEAN DATA
# ==========================================

df = clean_fatality_column(df)

df = clean_year_column(df)

df = clean_age_column(df)

df = classify_diving_activity(df)


# ==========================================
# 7. REMOVE UNNECESSARY COLUMNS
# ==========================================

df = remove_unnecessary_columns(df)


# ==========================================
# 8. CHECK MISSING VALUES
# ==========================================

print("\n--- MISSING VALUES ---")

print(check_missing_values(df))


# ==========================================
# 9. EXPLORE DATASET
# ==========================================

explore_data(df)


# ==========================================
# 10. INSPECT ALL DIVING-RELATED ACTIVITIES
# ==========================================

print("\n--- ALL DIVING-RELATED ACTIVITIES ---")

diving_activities = df[
    df["activity"].str.contains(
        "diving",
        case=False,
        na=False
    )
]

print(
    diving_activities["activity"]
    .value_counts()
    .to_string()
)

# ==========================================
# DIVING ACTIVITY CLASSIFICATION
# ==========================================

print("\n--- DIVING ACTIVITY CLASSIFICATION ---")

print(
    diving_activities["diving_category"]
    .value_counts(dropna=False)
)

print("\n--- SURFACE MENTIONS ---")

print(
    diving_activities["surface_mentioned"]
    .value_counts()
)


# ==========================================
# INVESTIGATE UNCLEAR DIVING ACTIVITIES
# ==========================================

print("\n--- UNCLEAR DIVING ACTIVITIES ---")

unclear_activities = diving_activities[
    diving_activities["diving_category"] == "Other / unclear diving"
]

print(
    unclear_activities["activity"]
    .value_counts()
    .to_string()
)


# ==========================================
# INVESTIGATE MIXED DIVING ACTIVITIES
# ==========================================

print("\n--- MIXED DIVING ACTIVITIES ---")

mixed_activities = diving_activities[
    diving_activities["diving_category"] == "Other / mixed diving"
]

print(
    mixed_activities["activity"]
    .value_counts()
    .to_string()
)


# ==========================================
# INVESTIGATE SURFACE MENTIONS
# ==========================================

print("\n--- ACTIVITIES MENTIONING THE SURFACE ---")

surface_activities = diving_activities[
    diving_activities["surface_mentioned"] == True
]

print(
    surface_activities["activity"]
    .value_counts()
    .to_string()
)

# ==========================================
# 11. TOP COUNTRIES - ALL INCIDENTS
# ==========================================

print("\n--- TOP 10 COUNTRIES ---")

print(
    analyze_attacks_by_country(df).head(10)
)


# ==========================================
# 12. TOP ACTIVITIES - ALL INCIDENTS
# ==========================================

print("\n--- TOP 10 ACTIVITIES ---")

print(
    analyze_attacks_by_activity(df).head(10)
)


# ==========================================
# 13. FATALITY DISTRIBUTION - ALL INCIDENTS
# ==========================================

print("\n--- FATALITY DISTRIBUTION ---")

print(analyze_fatalities(df))


# ==========================================
# 14. INSPECT YEAR DATA
# ==========================================

inspect_years(df)


# ==========================================
# 15. DIVING-RELATED DATASET OVERVIEW
# ==========================================

print("\n--- DIVING-RELATED DATASET OVERVIEW ---")

print("Total diving-related incidents:", len(diving_activities))

print("\nMissing countries:")
print(diving_activities["country"].isna().sum())

print("\nMissing locations:")
print(diving_activities["location"].isna().sum())

print("\nMissing fatality information:")
print(diving_activities["fatal_y/n"].isna().sum())


# ==========================================
# 16. DIVING INCIDENTS BY COUNTRY
# ==========================================

print("\n--- DIVING INCIDENTS BY COUNTRY ---")

print(
    diving_activities["country"]
    .value_counts()
    .head(15)
)


# ==========================================
# 17. DIVING INCIDENTS BY FATALITY
# ==========================================

print("\n--- DIVING INCIDENTS BY FATALITY ---")

print(
    diving_activities["fatal_y/n"]
    .value_counts(dropna=False)
)


# ==========================================
# FATALITY COMPARISON BY DIVING CATEGORY
# ==========================================

print("\n--- FATALITY COMPARISON BY DIVING CATEGORY ---")

fatality_comparison = compare_fatalities_by_diving_category(df)

print(fatality_comparison.to_string())

# ==========================================
# 18. DIVING INCIDENTS BY LOCATION
# ==========================================

print("\n--- TOP 20 DIVING INCIDENT LOCATIONS ---")

print(
    diving_activities["location"]
    .value_counts()
    .head(20)
)