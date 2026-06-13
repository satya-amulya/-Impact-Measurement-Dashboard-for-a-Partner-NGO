import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker('en_IN')

# ====================================
# NUMBER OF RECORDS
# ====================================

n = 1000

# ====================================
# CITY-STATE PAIRS
# ====================================

cities_states = [
    ("Hyderabad", "Telangana"),
    ("Warangal", "Telangana"),
    ("Vijayawada", "Andhra Pradesh"),
    ("Visakhapatnam", "Andhra Pradesh"),
    ("Bengaluru", "Karnataka"),
    ("Mysuru", "Karnataka"),
    ("Chennai", "Tamil Nadu"),
    ("Mumbai", "Maharashtra"),
    ("Pune", "Maharashtra"),
    ("Delhi", "Delhi")
]

# ====================================
# PROGRAMS
# ====================================

programs = [
    "General Health Camp",
    "Maternal Health",
    "Child Nutrition",
    "Vaccination Drive",
    "Diabetes Screening",
    "Eye Care Camp"
]

# ====================================
# CAMP TYPES
# ====================================

camp_types = [
    "Urban Health Camp",
    "Rural Health Camp",
    "Mobile Clinic",
    "School Health Camp"
]

# ====================================
# DISEASES
# ====================================

diseases = [
    "Diabetes",
    "diabetes",
    "DIABETES",
    "Hypertension",
    "Malnutrition",
    "Eye Disorder",
    "Respiratory Illness",
    "Blood Cancer",
    "Skin Cancer",
    "Lung Cancer",
    "Tuberculosis",
    "Anemia",
    "Heart Disease"
]

# ====================================
# DATA GENERATION
# ====================================

data = []

for i in range(n):

    city, state = random.choice(cities_states)

    # Rural/Urban Assignment
    area_type = random.choices(
        ["Rural", "Urban"],
        weights=[65, 35]
    )[0]

    # Insurance depends on Area Type
    if area_type == "Rural":
        insurance_status = random.choices(
            ["Insured", "Uninsured"],
            weights=[20, 80]
        )[0]
    else:
        insurance_status = random.choices(
            ["Insured", "Uninsured"],
            weights=[60, 40]
        )[0]

    # Health Scores
    if insurance_status == "Uninsured":
        pre_score = random.randint(20, 55)
        improvement = random.randint(15, 35)
    else:
        pre_score = random.randint(40, 70)
        improvement = random.randint(5, 25)

    post_score = min(pre_score + improvement, 100)

    data.append({

        "Patient_ID": f"PAT{i+1:04d}",

        "Patient_Name": fake.name(),

        "Gender": random.choice([
            "Male",
            "Female",
            None
        ]),

        "Age": random.randint(1, 80),

        "Blood_Group": random.choice([
            "A+", "A-",
            "B+", "B-",
            "AB+", "AB-",
            "O+", "O-"
        ]),

        "City": city,

        "State": state,

        "Area_Type": area_type,

        "Country": "India",

        "Program_Name": random.choice(programs),

        "Camp_Type": random.choice(camp_types),

        "Insurance_Status": insurance_status,

        "Visit_Date": fake.date_between(
            start_date='-2y',
            end_date='today'
        ),

        "Disease_Category": random.choice(diseases),

        "Severity_Level": random.choice([
            "Low",
            "Medium",
            "High",
            None
        ]),

        "Pre_Health_Score": pre_score,

        "Post_Health_Score": post_score,

        "Treatment_Cost": random.choice(
            [random.randint(500, 15000)] * 9 +
            [50000]
        ),

        "Followup_Status": random.choice([
            "Completed",
            "Pending",
            "Missed"
        ])
    })

# ====================================
# CREATE DATAFRAME
# ====================================

df = pd.DataFrame(data)

# ====================================
# SAVE RAW DATASET
# ====================================

df.to_csv(
    "healthcare_ngo_raw.csv",
    index=False
)

print(df.head())
print("\nShape:", df.shape)
print("\nRaw healthcare dataset generated successfully!")