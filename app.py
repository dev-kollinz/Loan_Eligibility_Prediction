import streamlit as st
import pandas as pd
import joblib
st.set_page_config(page_title="Loan Eligibility and Credit Risk Prediction System", layout="wide")
st.markdown("""
<style>
.stButton > button {
    background-color: #00C2A8;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: bold;
}
.stButton > button:hover {
    background-color: #009E8A;
    color: white;
}
.stApp {
    background: linear-gradient(
        to bottom right,
        #BDBDBD 6%,
        #E0E0E0 55%,
        #F5F5F5 70%,
        #FFFFFF 20%
    );
    background-attachment: fixed;
}
/* Brown text */
.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp span {
    color: #426B8A;
}
</style>
""", unsafe_allow_html=True)


model = joblib.load('loan_eligibility_model.pkl')
scaler = joblib.load('loan_scaler.pkl')

st.title("Loan Eligibility and Credit Risk Prediction System")
st.subheader("Smart Loan Assesment")

st.write(
    "This system uses machine learnig to evaluate loan applications" "and predic whether an applicant is eligible for a loan approval" \
    "on financial and personal information."
)

st.write("Enter the applicant's details below to predict loan eligibility.")

st.header("Applicant Details")
st.write("Please fill in the following information about the applicant:")
gender = st.selectbox("Gender", ["Male", "Female"])

married = st.selectbox("Married", ["Yes", "No"])

dependents = st.selectbox("Dependents", ["0", "1", "2", "3"])

education = st.selectbox("Education", ["Graduate", "Not Graduate"])

self_employed = st.selectbox("Self Employed", ["Yes", "No"])

st.header("Financial Details")
st.write("Please provide the applicant's financial information below:")
applicant_income = st.number_input("Applicant Income ($)", min_value=0.0, step=1000.0)

coapplicant_income = st.number_input("Coapplicant Income ($)", min_value=0.0, step=1000.0)

loan_amount = st.number_input("Loan Amount ($) ", min_value=0.0, step=1000.0)

loan_term = st.selectbox("Loan Amount Term", [360, 180, 120, 84, 60, 36, 12])

st.header("Credit History and Property Information")
credit_history = st.selectbox("Credit History", [1, 0])

property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])


gender = 1 if gender == "Male" else 0

married = 1 if married == "Yes" else 0

education = 1 if education == "Graduate" else 0

self_employed = 1 if self_employed == "Yes" else 0

property_rural = 1 if property_area == "Rural" else 0
property_semiurban = 1 if property_area == "Semiurban" else 0
property_urban = 1 if property_area == "Urban" else 0

input_data = pd.DataFrame([[
    gender,
    married,
    dependents,
    education,
    self_employed,
    applicant_income,
    coapplicant_income,
    loan_amount,
    loan_term,
    credit_history,
    property_rural,
    property_semiurban,
    property_urban
]], columns=[
    'Gender',
    'Married',
    'Dependents',
    'Education',
    'Self_Employed',
    'ApplicantIncome',
    'CoapplicantIncome',
    'LoanAmount',
    'Loan_Amount_Term',
    'Credit_History',
    'Property_Area_Rural',
    'Property_Area_Semiurban',
    'Property_Area_Urban'
])

if st.button("Predict Loan Eligibility",type="primary",use_container_width=True):
    input_data_scaled = scaler.transform(input_data)

    prediction = model.predict(input_data_scaled)

    if prediction[0] == 1:
        st.success("✅Loan Application Approved.")
    else:
        st.error("❌Loan Application Not Approved.")

st.divider()

st.caption("Developed as a Machine Learning Project by Collins")
st.caption("Loan Eligibility Prediction System")


st.sidebar.title("About")

st.sidebar.write(
    "This application uses machine learning to predict loan eligibility based on applicant information."
)

st.sidebar.info(
    "The prediction is an automated assessment and should be treated as a final bank decision."
)


st.info(
    "Disclaimer: This application is for educational purposes only and should not be used as a substitute for professional financial advice."
)
