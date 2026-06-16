import os
import streamlit as st

st.write("Current Directory:", os.getcwd())
st.write("Files:", os.listdir())

model = pickle.load(open("model.pkl", "rb"))

training_columns = [
    'age',
    'distance_to_clinic_km',
    'region_Rural',
    'region_Semi-Urban',
    'region_Urban',
    'health_insurance_No',
    'health_insurance_Yes'
]

st.set_page_config(
    page_title="Women Healthcare Access Prediction",
 
    layout="centered"
)

st.title(" Women Healthcare Access Prediction System")

st.markdown(
    """
    This system predicts whether a woman is likely to have
    healthcare access based on the trained machine learning model.
    """
)

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=25
)

distance = st.number_input(
    "Distance to Clinic (km)",
    min_value=0.0,
    value=5.0
)

region = st.selectbox(
    "Region",
    ["Urban", "Semi-Urban", "Rural"]
)

insurance = st.selectbox(
    "Health Insurance",
    ["Yes", "No"]
)

if st.button("Predict Healthcare Access"):

    user_data = pd.DataFrame({
        "age": [age],
        "distance_to_clinic_km": [distance],
        "region": [region],
        "health_insurance": [insurance]
    })

    user_data = pd.get_dummies(user_data)

    user_data = user_data.reindex(
        columns=training_columns,
        fill_value=0
    )

    prediction = model.predict(user_data)[0]

    probability = model.predict_proba(user_data)
    confidence = max(probability[0]) * 100

    st.markdown("---")

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("✅ Healthcare Access Available")
    else:
        st.error("❌ Limited Healthcare Access")

    st.write(f"Model Confidence: {confidence:.2f}%")

    st.markdown("---")

    st.subheader("Explanation")

    st.write(f"Age: {age}")
    st.write(f"Distance to Clinic: {distance} km")
    st.write(f"Region: {region}")
    st.write(f"Health Insurance: {insurance}")

    if prediction == 1:
        st.info(
            "Based on patterns learned from the training dataset, the model predicts that the woman is likely to have access to healthcare services."
        )
    else:
        st.warning(
            "Based on patterns learned from the training dataset, the model predicts that the woman may face barriers to accessing healthcare services."
        )

    st.markdown("---")
