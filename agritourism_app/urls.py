from django.urls import path
from . import views  # Import views from the same app

urlpatterns = [
    path('', views.home, name='home'),  # Homepage
    path('chatbot/', views.chatbot, name='chatbot'),
    path('business-plan/', views.business_plan, name='business_plan'),
    path('marketing-strategy/', views.marketing_strategy, name='marketing_strategy'),
    path('risk-management/', views.risk_management, name='risk_management'),
    path('compliance-check/', views.compliance_check, name='compliance_check'),
    path('impact-assessment/', views.impact_assessment, name='impact_assessment'),
]
