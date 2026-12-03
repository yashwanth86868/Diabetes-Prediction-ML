# # imports necessary libraries. streamlit is used to create the web application
# import streamlit as st
# import numpy as np
# import pickle

# #Reading pickle file as file
# with open('final_model.pkl', 'rb') as file:
#     loaded_model = pickle.load(file)# Load the model from the pickle file

# # Define the mean and standard deviation of the training data
# mean_values = [41.885856, 0.07485, 0.03942, 27.320767, 5.527507, 138.058060]
# std_values = [22.516840, 0.26315, 0.194593, 6.636783, 1.070672, 40.708136]

# # Create a Streamlit app title of streamlit page
# st.title('Diabetes Prediction')

# # Define input sliders for user input
# age = st.slider('Age', min_value=0, max_value=100, value=50)
# hypertension = st.slider('Hypertension', min_value=0, max_value=1, value=0)
# heart_disease = st.slider('Heart Disease', min_value=0, max_value=1, value=0)
# bmi = st.slider('BMI', min_value=10.0, max_value=50.0, value=25.0, step=0.1)
# HbA1c_level = st.slider('HbA1c Level', min_value=4.0, max_value=15.0, value=7.0, step=0.1)
# blood_glucose_level = st.slider('Blood Glucose Level', min_value=50, max_value=400, value=100)

# # Function to scale the input features manually
# def scale_features(age, hypertension, heart_disease, bmi, HbA1c_level, blood_glucose_level):
#     scaled_features = [(x - mean) / std for x, mean, std in zip(
#         [age, hypertension, heart_disease, bmi, HbA1c_level, blood_glucose_level],
#         mean_values, std_values
#     )]
#     return scaled_features

# # Function to make predictions
# def make_prediction(scaled_features):
#     prediction = loaded_model.predict([scaled_features])
#     return prediction

# # Predict button
# if st.button('Predict'):
#     scaled_features = scale_features(age, hypertension, heart_disease, bmi, HbA1c_level, blood_glucose_level)
#     prediction = make_prediction(scaled_features)
#     st.write('Prediction:', 'Diabetic' if prediction[0] == 1 else 'Not Diabetic')




import streamlit as st
import numpy as np
import pandas as pd
import requests


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Diabetes Prediction AI",
    page_icon="🩺",
    layout="wide"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}

.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD ML MODEL AND SCALER
# ==========================================

API_URL = "http://127.0.0.1:8000/predict"


def predict_diabetes(patient_data):

    try:

        response = requests.post(
            API_URL,
            json=patient_data,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.ConnectionError:

        st.error("Cannot connect to FastAPI backend.")
        return None

    except requests.exceptions.Timeout:

        st.error("API request timed out.")
        return None

    except requests.exceptions.HTTPError:

        st.error(f"API error: {response.text}")
        return None




# ==========================================
# 4. APPLICATION HEADER
# ==========================================

st.title("🩺 Diabetes Prediction AI")

st.markdown("""
### Machine Learning Based Health Prediction System

Enter the required health parameters to obtain
a prediction from the trained machine learning model.
""")

st.divider()


# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("About Application")

st.sidebar.info("""
This application uses a trained Machine Learning
model to predict diabetes status based on
six input features.

Technology Stack:

- Python
- Streamlit
- NumPy
- Pandas
- Scikit-learn
- Machine Learning
""")

st.sidebar.warning("""
Educational demonstration only.
This application cannot diagnose diabetes.
""")


# ==========================================
# 6. USER INPUT SECTION
# ==========================================

st.subheader("Patient Information")

col1, col2, col3 = st.columns(3)

with col1:

    age = st.number_input(
        "Age",
        min_value=0,
        max_value=100,
        value=50
    )

    hypertension = st.selectbox(
        "Hypertension",
        options=[0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )


with col2:

    heart_disease = st.selectbox(
        "Heart Disease",
        options=[0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    bmi = st.number_input(
        "BMI",
        min_value=10.0,
        max_value=70.0,
        value=25.0,
        step=0.1
    )


with col3:

    hba1c = st.number_input(
        "HbA1c Level",
        min_value=3.0,
        max_value=20.0,
        value=5.5,
        step=0.1
    )

    glucose = st.number_input(
        "Blood Glucose Level",
        min_value=30,
        max_value=500,
        value=100
    )


st.divider()


# ==========================================
# 7. FEATURE PREPROCESSING
# ==========================================

def preprocess_input():

    feature_names = [
        "age",
        "hypertension",
        "heart_disease",
        "bmi",
        "HbA1c_level",
        "blood_glucose_level"
    ]

    input_data = pd.DataFrame(
        [[
            age,
            hypertension,
            heart_disease,
            bmi,
            hba1c,
            glucose
        ]],
        columns=feature_names
    )

    scaled_data = scaler.transform(input_data)

    return scaled_data


# ==========================================
# 8. PREDICTION FUNCTION
# ==========================================
import requests

API_URL = "http://backend:8001/predict"


def predict_diabetes(patient_data):

    try:

        response = requests.post(
            API_URL,
            json=patient_data,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:

        st.error(f"API connection failed: {error}")

        return None


# ==========================================
# 9. PREDICTION BUTTON
# ==========================================
if st.button("🔍 Predict Diabetes Status"):

    patient_data = {

        "age": age,

        "hypertension": hypertension,

        "heart_disease": heart_disease,

        "bmi": bmi,

        "HbA1c_level": hba1c,

        "blood_glucose_level": glucose

    }

    result = predict_diabetes(patient_data)

    if result is not None:

        st.divider()

        st.subheader("Prediction Results")

        if result["prediction"] == 1:

            st.error("Model Prediction: Positive")

        else:

            st.success("Model Prediction: Negative")

        if result["probability"] is not None:

            probability = result["probability"]

            col1, col2 = st.columns(2)

            col1.metric(
                "Model Probability",
                f"{probability * 100:.2f}%"
            )

            col2.metric(
                "Prediction",
                result["result"]
            )

            st.progress(probability)

        st.caption(
            "Educational demonstration only. "
            "This model cannot diagnose diabetes."
        )


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption("""
Developed using Python, Streamlit and Machine Learning.

For educational purposes only. Not a medical diagnostic tool.
""")