
import pandas as pd


# ==========================================
# 1. CLEAN COLUMN NAMES
# ==========================================

def clean_column_names(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


# ==========================================
# 2. REMOVE DUPLICATE ROWS
# ==========================================

def remove_duplicates(df):

    df = df.drop_duplicates()

    return df


# ==========================================
# 3. CHECK MISSING VALUES
# ==========================================

def check_missing_values(df):

    missing_values = df.isnull().sum()

    return missing_values


# ==========================================
# 4. CLEAN FATALITY COLUMN
# ==========================================

def clean_fatality_column(df):

    df["fatal_y/n"] = (
        df["fatal_y/n"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    # Keep only valid Y and N values
    df.loc[
        ~df["fatal_y/n"].isin(["Y", "N"]),
        "fatal_y/n"
    ] = pd.NA

    return df


# ==========================================
# 5. CLEAN YEAR COLUMN
# ==========================================

def clean_year_column(df):

    # Replace year 0 with missing values
    df.loc[df["year"] == 0, "year"] = pd.NA

    # Convert year to nullable integer format
    df["year"] = df["year"].astype("Int64")

    return df


# ==========================================
# 6. CLEAN AGE COLUMN
# ==========================================

def clean_age_column(df):

    # Convert age values to text and remove extra spaces
    age = df["age"].astype("string").str.strip()

    # Remove question marks at the end of approximate ages
    # Example: "20?" becomes "20"
    age = age.str.replace(r"\?$", "", regex=True)

    # Convert values into numbers
    # Values that cannot be converted become missing (NA)
    df["age_numeric"] = pd.to_numeric(
        age,
        errors="coerce"
    ).astype("Int64")

    return df


# ==========================================
# 7. REMOVE UNNECESSARY COLUMNS
# ==========================================

def remove_unnecessary_columns(df):

    columns_to_drop = [
        "unnamed:_21",
        "unnamed:_22"
    ]

    df = df.drop(columns=columns_to_drop)

    return df


# ==========================================
# 8. CLASSIFY DIVING ACTIVITIES
# ==========================================


# ==========================================
# 8. CLASSIFY DIVING ACTIVITIES
# ==========================================

def classify_diving_activity(df):

    def classify_activity(activity):

        if pd.isna(activity):
            return "Missing activity"

        # Standardise descriptions
        activity = str(activity).lower().strip()
        activity = activity.replace("-", " ")

        # Identify freediving
        free_diving = any(term in activity for term in [
            "free diving",
            "freediving",
            "skin diving",
            "skindiving"
        ])

        # Identify scuba and hookah diving
        scuba_diving = any(term in activity for term in [
            "scuba",
            "hookah",
            "closed circuit"
        ])

        # Identify specialised diving
        specialised_diving = any(term in activity for term in [
            "pearl diving",
            "pearl shell",
            "diving for pearl",
            "diving for pearls",
            "hard hat diving",
            "hardhat diving",
            "helmet diving",
            "diving (helmet)",
            "dress diving",
            "full diving dress",
            "commercial salvage diving",
            "technical diving",
            "tech diving",
            "surface supplied air"
        ])

        # Identify spearfishing
        spearfishing = "spearfishing" in activity

        # Mixed activities take priority
        if spearfishing and (
            free_diving or scuba_diving or "diving" in activity
        ):
            return "Other / mixed diving"

        # Classify specialised diving
        elif specialised_diving:
            return "Commercial / specialised diving"

        # Classify freediving
        elif free_diving:
            return "Freediving"

        # Classify scuba and hookah diving
        elif scuba_diving:
            return "Scuba / hookah diving"

        # Keep other descriptions separate
        elif "diving" in activity:
            return "Other / unclear diving"

        else:
            return "Not diving-related"

    # Create the new category column
    df["diving_category"] = df["activity"].apply(
        classify_activity
    )

    # ======================================
    # IDENTIFY SURFACE-RELATED DESCRIPTIONS
    # ======================================

    surface_phrases = [
        "on the surface",
        "at the surface",
        "on surface",
        "at surface",
        "but at surface",
        "but on surface",
        "resting on the surface",
        "resting on surface",
        "floating on the surface",
        "floating on surface",
        "treading water",
        "surfacing",
        "swimming on surface",
        "standing in the water"
    ]

    df["surface_mentioned"] = (
        df["activity"]
        .str.lower()
        .apply(
            lambda activity: (
                any(
                    phrase in activity
                    for phrase in surface_phrases
                )
                if isinstance(activity, str)
                else False
            )
        )
    )

    return df

    # ======================================
    # FLAG ACTIVITIES MENTIONING THE SURFACE
    # ======================================

    surface_phrases = [
        "on the surface",
        "at the surface",
        "on surface",
        "at surface",
        "resting on the surface",
        "floating on the surface",
        "treading water",
        "surfacing",
        "swimming on surface"
    ]

    df["surface_mentioned"] = (
        df["activity"]
        .str.lower()
        .str.contains(
            "|".join(surface_phrases),
            na=False,
            regex=True
        )
    )

    return df
