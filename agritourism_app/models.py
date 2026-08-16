from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator

class BusinessPlan(models.Model):
    LOCATION_CHOICES = [
        ('Urban', 'Urban Area'),
        ('Suburban', 'Suburban Area'),
        ('Rural', 'Rural Area'),
    ]
    Budget = models.FloatField(validators=[MinValueValidator(0.01)])
    Location = models.CharField(max_length=100, choices=LOCATION_CHOICES)
    Customer = models.CharField(max_length=100, help_text="What kind of customer are you focusing on?")
    Marketing_Channel = models.CharField(max_length=100, help_text="e.g. Social Media, Email, Print Ads, TV, radio, Event")
    Years_in_Operation = models.IntegerField(validators=[MinValueValidator(0)])
    Business_Goal = models.CharField(max_length=100, help_text="e.g. Growth, Expansion, Survival, Brand Awareness")

    class Meta:
        verbose_name = "Business Plan"
        verbose_name_plural = "Business Plans"
        ordering = ['Budget']

        indexes = [
            models.Index(fields=['Location']),
        ]
    def __str__(self):
        return f"Business Plan - {self.Budget}"

class MarketingStrategy(models.Model):
    TARGET_AUDIENCE_CHOICES = [
        ('Locals & Domestic Tourists', 'Locals & Domestic Tourists'),
        ('International Tourists', 'International Tourists'),
        ('Families', 'Families'),
        ('Young Adults', 'Young Adults'),
        ('Seniors(65+)', 'Seniors(65+)'),
        ('Groups(Corporate, School,etc.)', 'Groups(Corporate, School,etc.)'),
    ]
    CHANNEL_PREFERENCE_CHOICES = [
        ('Social Media Platforms', 'Social Media Platforms e.g., Instagram, Facebook, TikTok'),
        ('Digital Marketing', 'Digital Marketing e.g., email marketing, Search Engine Optimization (SEO), Pay-Per-Click (PPC) advertising'),
        ('Traditionl Media', 'Traditionl Media e.g., newspapers, radio, TV'),
        ('Direct Marketing', 'Direct Marketing e.g., flyers, brochures, mailers'),
        ('Public Relations', 'Public Relations e.g., press releases, media outreach, influencer partnerships'),
    ]   
    Marketing_Budget = models.FloatField(help_text="Enter the budget allocated for the marketing campaign.")
    Target_Audience = models.CharField(max_length=100, choices=TARGET_AUDIENCE_CHOICES)
    Offering_Type = models.CharField(max_length=100, help_text="Specify the product or service.")
    Channel_Preference = models.CharField(max_length=100, choices=CHANNEL_PREFERENCE_CHOICES)
    Marketing_Goal = models.CharField(max_length=100, help_text="e.g. Sales, Repeat Visitors, Engagement, Brand Awareness")

    def __str__(self):
        return f"Marketing Strategy - {self.Campaign_Budget}"

class RiskManagement(models.Model):
    RISK_SEVERITY_CHOICES = [
        ('1:Negligible', '1:Negligible'),
        ('2:Minor', '2:Minor'),
        ('3:Moderate', '3:Moderate'),
        ('4:Major', '4:Major'),
        ('5:Catastrophic', '5:Catastrophic'),
    ]
    RISK_LIKELIHOOD_CHOICES = [
        ('1:Remote', '1:Remote'),
        ('2:Unlikely', '2:Unlikely'),
        ('3:Moderate', '3:Moderate'),
        ('4:Likely', '4:Likely'),
        ('5:Almost Certain', '5:Almost Certain'),
    ]
    MITIGATION_EFFECTIVENESS_CHOICES = [
        ('1:Ineffective', '1:Ineffective'),
        ('2:Minimally Effective', '2:Minimally Effective'),
        ('3:Moderately Effective', '3:Moderately Effective'),
        ('4:Highly Effective', '4:Highly Effective'),
        ('5:Completely Eliminates Risk', '5:Completely Eliminates Risk'),
    ]
    Activity_Type = models.CharField(max_length=100, help_text="e.g. Farm Tour, Hayride, Workshop")
    Visitor_Count = models.IntegerField(help_text="Total number of visitors for this activity.")
    Risk_Severity = models.CharField(max_length=100, choices=RISK_SEVERITY_CHOICES)
    Risk_Likelihood = models.CharField(max_length=100, choices=RISK_LIKELIHOOD_CHOICES)
    Risk_Score = models.CharField(max_length=100, help_text="Multiply the Risk Severity rating by the likelihood rating to obtain a risk score.")
    Mitigation_Strategies = models.CharField(max_length=100, help_text="e.g. Regular inspections, Safety training, Strict hygiene practices")
    Mitigation_Effectiveness = models.CharField(max_length=100, choices=MITIGATION_EFFECTIVENESS_CHOICES)
    
    @property
    def calculated_risk_score(self):
        severity = int(self.Risk_Severity.split(':')[0])
        likelihood = int(self.Risk_Likelihood.split(':')[0])
        return severity * likelihood

    def __str__(self):
        return f"Risk Management - {self.Activity_Type}"

class ComplianceCheck(models.Model):
    INDUSTRY_STANDARD_CHOICES = [
        ('Local Zoning', 'Local Zoning Regulations'),
        ('Fire Safety', 'Fire Safety Compliance'),
        ('ADA', 'Americans with Disabilities Act (ADA) Compliance'),
        ('HACCP', 'Hazard Analysis and Critical Control Points (HACCP)'),
    ]
    Facility_Type = models.CharField(max_length=100, help_text="Specify the type, e.g. Food Stand, Petting Zoo, Event Space")
    Operation_Capacity = models.CharField(max_length=100, help_text="Specify the visitor count in normal operations.")
    Industry_Standard = models.CharField(max_length=100, choices=INDUSTRY_STANDARD_CHOICES)

    def __str__(self):
        return f"Compliance Check - {self.Facility_Type}"

def validate_kpi(value, choices):
    """Ensure that the KPI value is valid."""
    valid_choices = [choice[0] for choice in choices]
    if value not in valid_choices:
        raise ValidationError(f"Invalid KPI: {value}. Must be one of {valid_choices}")

class ImpactAssessment(models.Model):
    ENVIRONMENTAL_KPIS_CHOICES = [
        ('Land Management', 'Land Management'),
        ('Biodiversity Conservation', 'Biodiversity Conservation'),
        ('Carbon Sequestration', 'Carbon Sequestration'),
    ]
    SOCIAL_KPIS_CHOICES = [
        ('Community Engagement', 'Community Engagement'),
        ('Fair Labor Practices', 'Fair Labor Practices'),
        ('Cultural Preservation', 'Cultural Preservation'),
    ]
    ECONOMIC_KPIS_CHOICES = [
        ('Annual Revenue Generation', 'Annual Revenue Generation'),
        ('Job Creation', 'Job Creation'),
        ('Economic Impact on the Community', 'Economic Impact on the Community'),
    ]
    Community_Population = models.CharField(max_length=100, help_text="Specify the population of your county.")
    Environmental_KPIs = models.CharField(max_length=100, choices=ENVIRONMENTAL_KPIS_CHOICES)
    Social_KPIs = models.CharField(max_length=100, choices=SOCIAL_KPIS_CHOICES)
    Economic_KPIs = models.CharField(max_length=100, choices=ECONOMIC_KPIS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Weights
    ENVIRONMENTAL_WEIGHT = 0.3
    SOCIAL_WEIGHT = 0.3
    ECONOMIC_WEIGHT = 0.4

    # Weighted Scores
    @property
    def weighted_environmental_score(self):
        return ENVIRONMENTAL_KPI_SCORES.get(self.Environmental_KPIs, 0)
    @property
    def weighted_social_score(self):
        return SOCIAL_KPI_SCORES.get(self.Social_KPIs, 0)
    @property
    def weighted_economic_score(self):
        return ECONOMIC_KPI_SCORES.get(self.Economic_KPIs, 0)
    @property
    def total_weighted_score(self):
        return (
            self.weighted_environmental_score * self.ENVIRONMENTAL_WEIGHT +
            self.weighted_social_score * self.SOCIAL_WEIGHT +
            self.weighted_economic_score * self.ECONOMIC_WEIGHT
        )
    @property
    def normalized_score(self):
        max_possible_score = (
            100 * self.ENVIRONMENTAL_WEIGHT +
            100 * self.SOCIAL_WEIGHT +
            100 * self.ECONOMIC_WEIGHT
        )
        return self.total_weighted_score / max_possible_score if max_possible_score else 0.0
    def clean(self):
        validate_kpi(self.Environmental_KPIs, self.ENVIRONMENTAL_KPIS_CHOICES)
        validate_kpi(self.Social_KPIs, self.SOCIAL_KPIS_CHOICES)
        validate_kpi(self.Economic_KPIs, self.ECONOMIC_KPIS_CHOICES)
        
    class Meta:
        indexes = [
            models.Index(fields=['Community_Population']),
        ]
    def __str__(self):
        return f"Impact Assessment - {self.Community_Population}"


