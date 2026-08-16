import joblib
import numpy as np

# 1. Business Planner Module
def load_business_model():
    # Load the pre-trained model for business planning
    model = joblib.load('agritourism_app/models/business_model.pkl')
    return model

def predict_business_plan(input_data):
    model = load_business_model()
    # Assume `input_data` is a dictionary or array with necessary features
    processed_data = np.array([
        input_data['Budget'],
        input_data['Location'],# Encode if this is categorical
        input_data['Customer'],
        input_data['Marketing_Channel'],
        input_data['Years_in_Operation'],
        input_data['Business_Goal'],
    ])
    prediction = model.predict([processed_data])  # Modify as per model requirements
    return prediction


# 2. Marketing Strategy Module
def load_marketing_model():
    model = joblib.load('agritourism_app/models/marketing_model.pkl')
    return model

def predict_marketing(input_data):
    model = load_marketing_model()
    # Convert input data to array (encode categorical fields if necessary)
    processed_data = np.array([
        input_data['Marketing_Budget'],
        input_data['Target_Audience'],# Encode if this is categorical
        input_data['Offering_Type'],
        input_data['Channel_Preference'],
        input_data['Marketing_Goal'],
    ])
    prediction = model.predict([processed_data])
    return prediction


# 3. Risk Management Module
def load_risk_management_model():
    model = joblib.load('agritourism_app/models/risk_management_model.pkl')
    return model

def predict_risk(input_data):
    model = load_risk_management_model()
    processed_data = np.array([
        input_data['Activity_Type'],# Encode if this is categorical
        input_data['Visitor_Count'],
        input_data['Risk_Severity'],# Encode if this is categorical
        input_data['Risk_Likelihood'],# Encode if this is categorical
        input_data['Risk_Score'],
        input_data['Mitigation_Strategies'],
        input_data['Mitigation_Effectiveness'],# Encode if this is categorical
    ])
    prediction = model.predict([processed_data])  # Modify as per model requirements
    return prediction


# 4. Regulatory Compliance Checker Module
def load_compliance_model():
    model = joblib.load('agritourism_app/models/compliance_model.pkl')
    return model

def predict_compliance(input_data):
    model = load_compliance_model()
    processed_data = np.array([
        input_data['Facility_Type'],
        input_data['Operation_Capacity'],
        input_data['Industry_Standard'],# Encode if this is categorical
    ])
    prediction = model.predict([processed_data])
    return prediction


# 5. Impact Assessment Module
def load_impact_model():
    model = joblib.load('agritourism_app/models/impact_model.pkl')
    return model

def predict_impact(input_data):
    model = load_impact_model()
    processed_data = np.array([
        input_data['Community_Population'],
        input_data['Environmental_KPIs'],  # Encode if this is categorical
        input_data['Social_KPIs'],  # Encode if this is categorical
        input_data['Economic_KPIs'],  # Encode if this is categorical
    ])
    prediction = model.predict([processed_data])
    return prediction
