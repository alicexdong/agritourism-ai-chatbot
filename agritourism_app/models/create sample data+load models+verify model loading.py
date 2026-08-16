Last login: Fri Nov  1 15:10:59 on ttys000
alicedong@Alices-Air ~ % cd /Users/alicedong/Documents/djangoai
alicedong@Alices-Air djangoai % source myenv/bin/activate
(myenv) alicedong@Alices-Air djangoai % cd agritourism_toolkit
(myenv) alicedong@Alices-Air agritourism_toolkit % python3
Python 3.12.4 (v3.12.4:8e8a4baf65, Jun  6 2024, 17:33:18) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import joblib
>>> from sklearn.dummy import DummyClassifier  # Example model, replace with your own

# Example: Business model (replace with your actual model)
business_model = DummyClassifier(strategy="most_frequent")
business_model.fit([[0], [1]], [0, 1])  # Replace with your actual training data
joblib.dump(business_model, 'agritourism_app/models/business_model.pkl')

# Repeat for other models
marketing_model = DummyClassifier(strategy="most_frequent")
marketing_model.fit([[0], [1]], [0, 1])
joblib.dump(marketing_model, 'agritourism_app/models/marketing_model.pkl')

# Risk Management model
risk_management_model = DummyClassifier(strategy="most_frequent")
risk_management_model.fit([[0], [1]], [0, 1])
joblib.dump(risk_management_model, 'agritourism_app/models/risk_management_model.pkl')

# Compliance model
compliance_model = DummyClassifier(strategy="most_frequent")
compliance_model.fit([[0], [1]], [0, 1])
joblib.dump(compliance_model, 'agritourism_app/models/compliance_model.pkl')

# Impact model
impact_model = DummyClassifier(strategy="most_frequent")
impact_model.fit([[0], [1]], [>>> 
# Example: Business model (replace with your actual model)
business_model = DummyClassifier(strategy="most_frequent")
business_model.fit([[0], [1]], [0, 1])  # Replace with your actual training data
joblib.dump(business_model, 'agritourism_app/models/business_model.pkl')

# Repeat for other models
marketing_model = DummyClassifier(strategy="most_frequent")
marketing_model.fit([[0], [1]], [0, 1])
joblib.dump(marketing_model, 'agritourism_app/models/marketing_model.pkl')

# Risk Management model
risk_management_model = DummyClassifier(strategy="most_frequent")
risk_management_model.fit([[0], [1]], [0, 1])
joblib.dump(risk_management_model, 'agritourism_app/models/risk_management_model.pkl')

# Compliance model
compliance_model = DummyClassifier(strategy="most_frequent")
compliance_model.fit([[0], [1]], [0, 1])
joblib.dump(compliance_model, 'agritourism_app/models/compliance_model.pkl')

# Impact model
impact_model = DummyClassifier(strategy="most_frequent")
impact_model.fit([[0], [1]], [0,>>> # Example: Business model (replace with your actual model)
>>> business_model = DummyClassifier(strategy="most_frequent")
>>> business_model.fit([[0], [1]], [0, 1])  # Replace with your actual training data
DummyClassifier(strategy='most_frequent')
>>> joblib.dump(business_model, 'agritourism_app/models/business_model.pkl')
['agritourism_app/models/business_model.pkl']
>>> 
>>> # Repeat for other models
>>> marketing_model = DummyClassifier(strategy="most_frequent")
>>> marketing_model.fit([[0], [1]], [0, 1])
DummyClassifier(strategy='most_frequent')
>>> joblib.dump(marketing_model, 'agritourism_app/models/marketing_model.pkl')
['agritourism_app/models/marketing_model.pkl']
>>> 
>>> # Risk Management model
>>> risk_management_model = DummyClassifier(strategy="most_frequent")
>>> risk_management_model.fit([[0], [1]], [0, 1])
DummyClassifier(strategy='most_frequent')
>>> joblib.dump(risk_management_model, 'agritourism_app/models/risk_management_model.pkl')
['agritourism_app/models/risk_management_model.pkl']
>>> 
>>> # Compliance model
>>> compliance_model = DummyClassifier(strategy="most_frequent")
>>> compliance_model.fit([[0], [1]], [0, 1])
DummyClassifier(strategy='most_frequent')
>>> joblib.dump(compliance_model, 'agritourism_app/models/compliance_model.pkl') 
['agritourism_app/models/compliance_model.pkl']
>>> 
>>> # Impact model
>>> impact_model = DummyClassifier(strategy="most_frequent")
>>> impact_model.fit([[0], [1]], [0, 1])
DummyClassifier(strategy='most_frequent')
>>> joblib.dump(impact_model, 'agritourism_app/models/impact_model.pkl')
['agritourism_app/models/impact_model.pkl']
>>> 
>>> import joblib
>>> 
>>> # Load Business Model
>>> def load_business_model():
...     model = joblib.load('agritourism_app/models/business_model.pkl')
...     return model
... 
>>> # Load Marketing Model
>>> def load_marketing_model():
...     model = joblib.load('agritourism_app/models/marketing_model.pkl')
...     return model
... 
>>> # Load Risk Management Model
>>> def load_risk_management_model():
...     model = joblib.load('agritourism_app/models/risk_management_model.pkl')
...     return model
... 
>>> # Load Compliance Model
>>> def load_compliance_model():
...     model = joblib.load('agritourism_app/models/compliance_model.pkl')
...     return model
... 
>>> # Load Impact Model
>>> def load_impact_model():
...     model = joblib.load('agritourism_app/models/impact_model.pkl')
...     return model
... 
>>> if __name__ == "__main__":
...     print("Business Model:", load_business_model())
...     print("Marketing Model:", load_marketing_model())
...     print("Risk Management Model:", load_risk_management_model())
...     print("Compliance Model:", load_compliance_model())
...     print("Impact Model:", load_impact_model())
... 
Business Model: DummyClassifier(strategy='most_frequent')
Marketing Model: DummyClassifier(strategy='most_frequent')
Risk Management Model: DummyClassifier(strategy='most_frequent')
Compliance Model: DummyClassifier(strategy='most_frequent')
Impact Model: DummyClassifier(strategy='most_frequent')
>>> 
