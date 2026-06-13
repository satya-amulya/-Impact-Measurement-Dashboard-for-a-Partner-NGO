import pandas as pd
import numpy as np

df = pd.read_csv("healthcare_ngo_raw.csv")

# ======================
# REMOVE DUPLICATES
# ======================

df = df.drop_duplicates(
    subset=["Patient_ID"]
)

# ======================
# HANDLE MISSING VALUES
# ======================

df["Gender"] = df["Gender"].fillna(
    df["Gender"].mode()[0]
)

df["Severity_Level"] = (
    df["Severity_Level"]
    .fillna("Medium")
)

# ======================
# STANDARDIZE TEXT
# ======================

df["Disease_Category"] = (
    df["Disease_Category"]
    .str.strip()
    .str.title()
)

df["Program_Name"] = (
    df["Program_Name"]
    .str.strip()
    .str.title()
)

# ======================
# OUTLIER TREATMENT
# ======================

q1 = df["Treatment_Cost"].quantile(0.25)
q3 = df["Treatment_Cost"].quantile(0.75)

iqr = q3 - q1

upper_limit = q3 + (1.5 * iqr)

df["Treatment_Cost"] = np.where(
    df["Treatment_Cost"] > upper_limit,
    upper_limit,
    df["Treatment_Cost"]
)

# ======================
# DATE FEATURES
# ======================

df["Visit_Date"] = pd.to_datetime(
    df["Visit_Date"]
)

df["Visit_Month"] = (
    df["Visit_Date"]
    .dt.strftime("%b")
)

df["Visit_Quarter"] = (
    "Q"
    + df["Visit_Date"]
    .dt.quarter.astype(str)
)

df["Visit_Year"] = (
    df["Visit_Date"]
    .dt.year
)

# ======================
# AGE GROUPS
# ======================

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0,18,35,60,100],
    labels=[
        "Child",
        "Young Adult",
        "Adult",
        "Senior"
    ]
)

# ======================
# DISEASE FAMILY
# ======================

family_map = {
    "Diabetes":"Chronic",
    "Hypertension":"Chronic",
    "Malnutrition":"Nutrition",
    "Eye Disorder":"Vision",
    "Respiratory Illness":"Respiratory",
    "Blood Cancer":"Cancer",
    "Skin Cancer":"Cancer",
    "Lung Cancer":"Cancer"

}

df["Disease_Family"] = (
    df["Disease_Category"]
    .map(family_map)
    .fillna("Other")
)

# ======================
# SAVE CLEAN DATA
# ======================

df.to_csv(
    "healthcare_ngo_cleaned.csv",
    index=False
)

print(df.head())
print(df.shape)