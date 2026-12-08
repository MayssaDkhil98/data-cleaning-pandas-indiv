
def explore_data(df):

    print("\n--- DATASET OVERVIEW ---")

    # Number of rows and columns
    print("Dataset shape:", df.shape)

    # Column names
    print("\nColumns:")
    print(df.columns.tolist())

    # Data types and non-null values
    print("\nDataset information:")
    df.info()

    # Statistical summary
    print("\nStatistical summary:")
    print(df.describe(include="all"))


def analyze_attacks_by_country(df):

    print("\n--- ATTACKS BY COUNTRY ---")

    result = df["country"].value_counts()

    return result


def analyze_attacks_by_activity(df):

    print("\n--- ATTACKS BY ACTIVITY ---")

    result = df["activity"].value_counts()

    return result



def analyze_fatalities(df):

    print("\n--- FATALITY DISTRIBUTION ---")

    result = df["fatal_y/n"].value_counts(dropna=False)

    return result


def inspect_years(df):

    print("\n--- YEAR DATA QUALITY ---")

    print("Missing years:", df["year"].isnull().sum())

    print("\nEarliest years:")
    print(df["year"].sort_values().head(15))

    print("\nLatest years:")
    print(df["year"].sort_values(ascending=False).head(15))

    print("\nYears equal to zero:")
    print(df[df["year"] == 0][["date", "year", "country", "activity"]])


def inspect_age(df):

    print("\n--- AGE DATA QUALITY ---")

    print("Missing ages:", df["age"].isnull().sum())

    print("\nAge data types:")
    print(df["age"].apply(type).value_counts())

    print("\nUnique age values:")
    print(df["age"].value_counts().head(30))

    print("\nSample age records:")
    print(df[["date", "activity", "age"]].dropna(subset=["age"]).sample(20, random_state=42))

import pandas as pd


def inspect_unusual_ages(df):

    print("\n--- UNUSUAL AGE VALUES ---")

    # Convert ages to numbers where possible
    numeric_ages = pd.to_numeric(df["age"], errors="coerce")

    # Find values that could not be converted
    unusual_ages = df[
        df["age"].notna() & numeric_ages.isna()
    ]

    print("Number of unusual age values:", len(unusual_ages))

    print("\nUnusual age values:")
    print(unusual_ages["age"].value_counts().head(50))


def inspect_age_outliers(df):

    print("\n--- CHECK SUSPICIOUS AGES ---")

    # Find records with ages below 5
    very_young = df[df["age_numeric"] < 5]

    print("\nAges below 5:")
    print(
        very_young[
            ["date", "country", "activity", "age", "age_numeric"]
        ].to_string(index=False)
    )

    # Find records with ages above 80
    older_people = df[df["age_numeric"] > 80]

    print("\nAges above 80:")
    print(
        older_people[
            ["date", "country", "activity", "age", "age_numeric"]
        ].to_string(index=False)
    )

# ==========================================
# COMPARE FATALITIES BY DIVING CATEGORY
# ==========================================

def compare_fatalities_by_diving_category(df):

    # Keep only records classified as diving activities
    diving_df = df[
        df["diving_category"].isin([
            "Freediving",
            "Scuba / hookah diving",
            "Commercial / specialised diving",
            "Other / mixed diving",
            "Other / unclear diving"
        ])
    ].copy()

    # Count fatal and non-fatal incidents by category
    outcome_counts = pd.crosstab(
        diving_df["diving_category"],
        diving_df["fatal_y/n"]
    )

    # Make sure both outcome columns exist
    outcome_counts = outcome_counts.reindex(
        columns=["N", "Y"],
        fill_value=0
    )

    # Rename columns
    outcome_counts = outcome_counts.rename(columns={
        "N": "Non-fatal",
        "Y": "Fatal"
    })

    # Count records with unknown fatality information
    outcome_counts["Unknown"] = (
        diving_df
        .groupby("diving_category")["fatal_y/n"]
        .apply(lambda values: values.isna().sum())
    )

    # Calculate total records with known outcomes
    outcome_counts["Known outcomes"] = (
        outcome_counts["Non-fatal"]
        + outcome_counts["Fatal"]
    )

    # Calculate fatality percentage
    outcome_counts["Fatality percentage"] = (
        outcome_counts["Fatal"]
        / outcome_counts["Known outcomes"]
        * 100
    ).round(1)

    # Sort by fatality percentage
    outcome_counts = outcome_counts.sort_values(
        "Fatality percentage",
        ascending=False
    )

    return outcome_counts
