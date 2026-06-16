import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("dataset.csv")

# ---------------- CLEANING ----------------

# Remove missing values
df = df.dropna()

# Remove invalid distances
df = df[df["Distance_to_Health_Facility_km"] > 0]

# Fix text inconsistencies
df["Education_Level"] = df["Education_Level"].replace({
    "primary": "Primary",
    "SECONDARY": "Secondary",
    "Unknown": "None"
})

df["Employment_Status"] = df["Employment_Status"].replace({
    "emp": "Employed",
    "jobless": "Unemployed"
})

df["Residence_Type"] = df["Residence_Type"].replace({
    "rural": "Rural"
})

# ---------------- SELECT ONLY 6 FEATURES ----------------

df = df[[
    "Age",
    "Education_Level",
    "Employment_Status",
    "Household_Wealth_Index",
    "Distance_to_Health_Facility_km",
    "Residence_Type",
    "Healthcare_Access"
]]

# ---------------- ENCODING ----------------

label_encoders = {}

categorical_cols = [
    "Education_Level",
    "Employment_Status",
    "Household_Wealth_Index",
    "Residence_Type"
]

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# ---------------- SPLIT ----------------

X = df.drop("Healthcare_Access", axis=1)
y = df["Healthcare_Access"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------- TRAIN MODEL ----------------

model = RandomForestClassifier()
model.fit(X_train, y_train)

# ---------------- SAVE MODEL ----------------

pickle.dump(model, open("model.pkl", "wb"))

print("✅ Model trained successfully!")