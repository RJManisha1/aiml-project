import pandas as pd
import numpy as np
import random

np.random.seed(2)
rows = 3000

education_levels = ["None", "Primary", "Secondary", "Higher"]
employment_status = ["Employed", "Unemployed"]
wealth_levels = ["Low", "Middle", "High"]
residence_types = ["Rural", "Urban"]

data = []

for _ in range(rows):
    age = np.random.randint(18, 65)
    education = random.choice(education_levels)
    employment = random.choice(employment_status)
    wealth = random.choice(wealth_levels)
    distance = np.random.randint(1, 50)
    residence = random.choice(residence_types)

    # extra columns
    marital = random.choice(["Single", "Married", "Widowed", "Divorced"])
    children = np.random.randint(0, 5)
    transport = random.choice(["Yes", "No"])
    insurance = random.choice(["Yes", "No"])
    internet = random.choice(["Yes", "No"])
    mobile = random.choice(["Yes", "No"])
    health_awareness = random.choice(["Low", "Medium", "High"])
    income = np.random.randint(2000, 30000)

    # introduce messy values
    if random.random() < 0.05:
        age = None
    if random.random() < 0.05:
        distance = -distance
    if random.random() < 0.05:
        education = random.choice(["primary", "SECONDARY", "Unknown"])

    # target logic
    score = 0
    if wealth == "High": score += 2
    if distance < 15 and distance > 0: score += 1
    if education in ["Secondary", "Higher"]: score += 1
    if residence == "Urban": score += 1
    if transport == "Yes": score += 1

    healthcare = 1 if score >= 3 else 0

    data.append([
        age, education, employment, wealth, distance, residence,
        marital, children, transport, insurance, internet,
        mobile, health_awareness, income, healthcare
    ])

columns = [
    "Age", "Education_Level", "Employment_Status",
    "Household_Wealth_Index", "Distance_to_Health_Facility_km",
    "Residence_Type", "Marital_Status", "Number_of_Children",
    "Transport_Access", "Health_Insurance", "Internet_Access",
    "Mobile_Phone", "Health_Awareness_Level",
    "Monthly_Income", "Healthcare_Access"
]

df = pd.DataFrame(data, columns=columns)
df.to_csv("dataset.csv", index=False)

print("Dataset created: dataset.csv")