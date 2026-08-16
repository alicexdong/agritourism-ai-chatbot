from django import forms
from .models import BusinessPlan, MarketingStrategy, RiskManagement, ComplianceCheck, ImpactAssessment

class BusinessPlanForm(forms.ModelForm):
    class Meta:
        model = BusinessPlan
        fields = '__all__'
        labels = {
            'Budget': 'Estimated Budget ($)',
            'Location': 'Business Location',
            'Customer': 'Customer Type',
            'Marketing_Channel': 'Marketing Channel',
            'Years_in_Operation': 'Years in Operation',
            'Business_Goal': 'Business Objective',
        }
        help_texts = {
            'Marketing_Channel': 'e.g., Social Media, Email, Print Ads, TV, Radio, Event.',
            'Business_Goal': 'e.g., Growth, Expansion, Survival, Brand Awareness.',
        }

class MarketingStrategyForm(forms.ModelForm):
    class Meta:
        model = MarketingStrategy
        fields = '__all__'
        labels = {
            'Marketing_Budget': 'Marketing Budget ($)',
            'Target_Audience': 'Target Audience',
            'Offering_Type': 'Product or Service Type',
            'Channel_Preference': 'Preferred Marketing Channel',
            'Marketing_Goal': 'Marketing Campaign Goal',
        }
        help_texts = {
            'Marketing_Budget': 'Enter the total budget for this marketing campaign.',
            'Channel_Preference': 'Choose the primary marketing channel for this campaign.',
            'Marketing_Goal': 'e.g., Increase Sales, Repeat Visitors, Brand Awareness.',
        }

class RiskManagementForm(forms.ModelForm):
    class Meta:
        model = RiskManagement
        fields = '__all__'
        labels = {
            'Activity_Type': 'Activity Type',
            'Visitor_Count': 'Number of Visitors',
            'Risk_Severity': 'Risk Severity',
            'Risk_Likelihood': 'Risk Likelihood',
            'Risk_Score': 'Calculated Risk Score',
            'Mitigation_Strategies': 'Mitigation Strategies',
            'Mitigation_Effectiveness': 'Effectiveness of Mitigation',
        }
        help_texts = {
            'Activity_Type': 'e.g., Farm Tour, Hayride, Workshop.',
            'Risk_Severity': 'Rate the severity of the risk on a scale of 1 (Negligible) to 5 (Catastrophic).',
            'Risk_Score': 'Multiply Risk Severity by Risk Likelihood to get the score.',
        }

class ComplianceCheckForm(forms.ModelForm):
    class Meta:
        model = ComplianceCheck
        fields = '__all__'
        labels = {
            'Facility_Type': 'Facility Type',
            'Operation_Capacity': 'Size of the Operation',
            'Industry_Standard': 'Compliance Standard',
        }
        help_texts = {
            'Facility_Type': 'Specify the type of facility, e.g., Food Stand, Petting Zoo, Event Space.',
            'Industry_Standard': 'Choose the applicable compliance standard, e.g., ADA, Fire Safety.',
        }

class ImpactAssessmentForm(forms.ModelForm):
    class Meta:
        model = ImpactAssessment
        fields = '__all__'
        labels = {
            'Community_Population': 'Community Population',
            'Environmental_KPIs': 'Environmental KPIs',
            'Social_KPIs': 'Social KPIs',
            'Economic_KPIs': 'Economic KPIs',
        }
        help_texts = {
            'Community_Population': 'Specify the population size of the community or region impacted.',
            'Environmental_KPIs': 'Select key environmental performance indicators, e.g., Carbon Sequestration.',
            'Social_KPIs': 'Choose key social impact metrics, e.g., Cultural Preservation.',
            'Economic_KPIs': 'Identify key economic indicators, e.g., Annual Revenue, Job Creation.',
        }
