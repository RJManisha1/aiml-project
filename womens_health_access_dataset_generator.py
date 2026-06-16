import pandas as pd
import numpy as np

np.random.seed(42)
rows = 1000  # larger dataset

# Age distribution: more women aged 20-40
ages = np.arange(18, 61)
age_probs = np.full_like(ages, 0.01, dtype=float)
age_probs[(ages >= 20) & (ages <= 40)] = 0.03
age_probs /= age_probs.sum()
age = np.random.choice(ages, size=rows, p=age_probs)

# Region distribution
region = np.random.choice(["Urban","Semi-Urban","Rural"], size=rows, p=[0.5,0.3,0.2])

# Income distribution
income_level = np.random.choice(["Low","Medium","High"], size=rows, p=[0.4,0.4,0.2])

# Education
education_level = np.random.choice(["No School","Primary","Secondary","Graduate","Postgraduate"], size=rows, p=[0.05,0.2,0.4,0.3,0.05])

# Distance to clinic in km (depends on region)
distance_to_clinic_km = []
for r in region:
    if r=="Urban":
        distance_to_clinic_km.append(round(np.random.uniform(0.5,5),2))
    elif r=="Semi-Urban":
        distance_to_clinic_km.append(round(np.random.uniform(1,10),2))
    else:
        distance_to_clinic_km.append(round(np.random.uniform(5,25),2))

# Transport access (urban more likely)
transport_access = ["Yes" if r=="Urban" else np.random.choice(["Yes","No"], p=[0.7,0.3]) for r in region]

# Marital status
marital_status = np.random.choice(["Single","Married","Divorced","Widowed"], size=rows, p=[0.3,0.6,0.05,0.05])

# Children count
children_count = []
for m in marital_status:
    if m=="Single":
        children_count.append(0)
    elif m=="Married":
        children_count.append(np.random.choice([0,1,2,3], p=[0.1,0.4,0.4,0.1]))
    else:
        children_count.append(np.random.choice([0,1,2], p=[0.5,0.4,0.1]))

# Employment
employment_status = np.random.choice(["Unemployed","Part-time","Full-time","Self-employed"], size=rows, p=[0.2,0.3,0.4,0.1])

# Health insurance
health_insurance = np.random.choice(["Yes","No"], size=rows, p=[0.35,0.65])

# Internet and smartphone access
internet_access = ["Yes" if r=="Urban" else np.random.choice(["Yes","No"], p=[0.6,0.4]) for r in region]
smartphone_access = ["Yes" if r!="Rural" else np.random.choice(["Yes","No"], p=[0.5,0.5]) for r in region]

# Awareness score
awareness_score = np.random.randint(1,11, size=rows)

# Previous checkups
previous_checkups_per_year = np.random.poisson(1, size=rows)

# Cultural barrier score
cultural_barrier_score = np.random.randint(1,11, size=rows)

# Clinic wait time
clinic_wait_time_days = np.random.randint(0,15, size=rows)

# Cost of visit
cost_of_visit = []
for inc in income_level:
    if inc=="High":
        cost_of_visit.append(np.random.randint(1000,3000))
    elif inc=="Medium":
        cost_of_visit.append(np.random.randint(500,1500))
    else:
        cost_of_visit.append(np.random.randint(100,800))

# Pregnancy
pregnancy_status = np.random.choice(["Pregnant","Not Pregnant"], size=rows, p=[0.1,0.9])

# Chronic disease
chronic_disease = np.random.choice(["Yes","No"], size=rows, p=[0.2,0.8])

# Extra attributes
nutrition_score = np.random.randint(1,11, size=rows)
sanitation_access = np.random.choice(["Good","Average","Poor"], size=rows, p=[0.5,0.3,0.2])
government_scheme_awareness = np.random.choice(["Yes","No"], size=rows, p=[0.3,0.7])
nearest_hospital_type = np.random.choice(["Private","Government","Clinic"], size=rows, p=[0.3,0.5,0.2])
family_support_score = np.random.randint(1,11, size=rows)
exercise_frequency = np.random.choice(["None","Low","Medium","High"], size=rows, p=[0.1,0.4,0.3,0.2])
diet_type = np.random.choice(["Vegetarian","Non-Vegetarian","Mixed"], size=rows, p=[0.3,0.4,0.3])
mental_health_score = np.random.randint(1,11, size=rows)

# Name columns (female names only, diverse cultures, no repeats)
first_names = [
    "Aisha", "Fatima", "Zara", "Sana", "Nadia", "Maya", "Amina", "Farah", "Riya", "Leila",
    "Emma", "Olivia", "Ava", "Sophia", "Isabella", "Mia", "Amelia", "Charlotte", "Emily", "Grace",
    "Chloe", "Hannah", "Madison", "Taylor", "Addison", "Lily", "Ariel", "Kayla", "Sofia", "Julia",
    "Yuki", "Akari", "Hana", "Mei", "Saki", "Yuna", "Rina", "Aya", "Mina", "Noa",
    "Sofia", "Lucia", "Camila", "Valentina", "Isabella", "Emma", "Sara", "Maya", "Lina", "Elena",
    "Zoey", "Layla", "Nora", "Mila", "Lea", "Nina", "Alina", "Anya", "Irina", "Ekaterina",
    "Aaliyah", "Imani", "Zuri", "Kiana", "Amara", "Noor", "Alina", "Tara", "Sana", "Inaya",
    "Claire", "Cecile", "Juliette", "Camille", "Sabrina", "Nadine", "Elise", "Siobhan", "Aoife", "Maeve",
    "Priya", "Anjali", "Sakshi", "Isha", "Riya", "Meera", "Tulsi", "Nisha", "Deepa", "Kavita",
    "Sara", "Laila", "Hana", "Maya", "Karla", "Ana", "Beatriz", "Carmen", "Isabel", "Valeria"
]

last_names = [
    "Khan", "Patel", "Singh", "Sharma", "Gupta", "Kaur", "Anand", "Choudhary", "Dutta", "Mehra",
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Martinez", "Lopez",
    "Anderson", "Taylor", "Thomas", "Hernandez", "Moore", "Martin", "Jackson", "Thompson", "White", "Harris",
    "Schmidt", "Müller", "Schneider", "Fischer", "Weber", "Mayer", "Wagner", "Becker", "Hoffmann", "Schulz",
    "Nakamura", "Yamamoto", "Takahashi", "Tanaka", "Watanabe", "Ito", "Sato", "Suzuki", "Takahashi", "Kato",
    "Kim", "Lee", "Park", "Choi", "Jung", "Kang", "Cho", "Yoon", "Choi", "Lim",
    "Gonzalez", "Rodriguez", "Lopez", "Martinez", "Hernandez", "Perez", "Gutierrez", "Sanchez", "Ramirez", "Cruz",
    "Rossi", "Ferrari", "Esposito", "Bianchi", "Romano", "Colombo", "Costa", "Guerra", "Ricci", "Marino",
    "Nunez", "Santos", "Reyes", "Silva", "Souza", "Oliveira", "Costa", "Rodrigues", "Souza", "Barros",
    "Smithson", "O'Connor", "Macdonald", "Rutherford", "Berg", "Larsen", "Svendsen", "Nielsen", "Johansson", "Korhonen"
]

from itertools import product
all_combinations = [f"{fn} {ln}" for fn, ln in product(first_names, last_names)]
np.random.shuffle(all_combinations)
selected = all_combinations[:rows]
name = selected
first_name, last_name = zip(*[n.split(" ", 1) for n in selected])

# Target variable: healthcare_access (some logic applied)
healthcare_access = []
for i in range(rows):
    score = 0
    if transport_access[i]=="Yes": score+=1
    if health_insurance[i]=="Yes": score+=1
    if awareness_score[i]>=5: score+=1
    if distance_to_clinic_km[i]<=10: score+=1
    if income_level[i]!="Low": score+=1
    healthcare_access.append(1 if score>=3 else 0)

# Build DataFrame
df = pd.DataFrame({
    "age": age,
    "region": region,
    "income_level": income_level,
    "education_level": education_level,
    "distance_to_clinic_km": distance_to_clinic_km,
    "transport_access": transport_access,
    "marital_status": marital_status,
    "children_count": children_count,
    "employment_status": employment_status,
    "health_insurance": health_insurance,
    "internet_access": internet_access,
    "smartphone_access": smartphone_access,
    "awareness_score": awareness_score,
    "previous_checkups_per_year": previous_checkups_per_year,
    "cultural_barrier_score": cultural_barrier_score,
    "clinic_wait_time_days": clinic_wait_time_days,
    "cost_of_visit": cost_of_visit,
    "pregnancy_status": pregnancy_status,
    "chronic_disease": chronic_disease,
    "nutrition_score": nutrition_score,
    "sanitation_access": sanitation_access,
    "government_scheme_awareness": government_scheme_awareness,
    "nearest_hospital_type": nearest_hospital_type,
    "family_support_score": family_support_score,
    "exercise_frequency": exercise_frequency,
    "first_name": first_name,
    "last_name": last_name,
    "name": name,
    "diet_type": diet_type,
    "mental_health_score": mental_health_score,
    "healthcare_access": healthcare_access
})

# Save CSV
output_file = "womens_health_access_dataset_realistic_new.csv"
df.to_csv(output_file, index=False)
print(f"Realistic dataset CSV generated successfully: {output_file}")