LOAN ELIGIBILITY PREDICTION USING SUPERVISED LEARNING
Project Overview
The Loan Eligibility Prediction System is a machine learning project developed to predict whether a loan applicant is likely to be approved or not approved based on their personal, financial and credit information.

The project uses supervised learning algorithms to analyse applicant information and generate predictions.
Project Objectives
- To develop a machine learning model for loan eligibility prediction.
- To preprocess and prepare loan application data.
- To train and evaluate different supervised learning algorithms.
- To develop an interactive web application for loan predictions.
- To make the prediction process easier and more accessible.
Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Visual Studio Code
- Google Colab
Machine Learning Algorithms
Three supervised learning algorithms were implemented:
1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
Model Performance
Algorithm	Accuracy
Logistic Regression	82%
Decision Tree	67%
Random Forest	77%
Logistic Regression achieved the highest overall accuracy among the three models.
Application Features
- User-friendly interface.
- Applicant information input.
- Automated loan eligibility prediction.
- Clear prediction results.
- Interactive Streamlit dashboard.
Installation
Install the required libraries:

pip install streamlit pandas numpy scikit-learn joblib
Running the Application
Run the following command in the terminal:

streamlit run app.py
Project Files
- app.py – Streamlit application.
- loan_eligibility_model.pkl – Trained machine learning model.
- loan_scaler.pkl – Saved feature scaler.
- .streamlit/config.toml – Application theme configuration.
Disclaimer
This project is developed for educational purposes as part of the Tech4Youth programme. Its predictions should not be treated as the sole basis for real-world lending decisions.