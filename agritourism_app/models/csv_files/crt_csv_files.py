import pandas as pd

# 1. Business Plan Module Data
business_data = pd.DataFrame({
    'Budget': [50000, 20000, 75000, 30000, 45000, 60000, 40000, 55000, 35000, 80000],
    'Location': ['Rural', 'Urban', 'Suburban', 'Rural', 'Urban', 'Rural', 'Suburban', 'Urban', 'Suburban', 'Rural'],
    'Customer': ['Families', 'Young Adults', 'Locals & Domestic Tourists', 'Locals', 'International Tourists', 'Seniors', 'Locals', 'Domestic Tourists', 'Families', 'Young Adults'],
    'Marketing_Channel': ['Social Media', 'Email', 'Print Ads', 'TV', 'Social Media', 'Radio', 'Print Ads', 'Events', 'Social Media', 'Influencer Partnership'],
    'Years_in_Operation': [5, 2, 7, 3, 4, 10, 8, 6, 3, 9],
    'Business_Goal': ['Expansion', 'Survival', 'Growth', 'Brand Awareness', 'Growth', 'Expansion', 'Survival', 'Growth', 'Brand Awareness', 'Growth'],
    'Action_Steps': [
        "Develop partnerships with local rural suppliers to scale operations and increase product variety for families.",
        "Introduce a loyalty program for young urban customers to retain repeat buyers and improve cash flow stability.",
        "Collaborate with suburban travel agencies to offer packages for tourists, including exclusive discounts.",
        "Expand agricultural offerings by adding a farm-to-table dining experience to attract and retain local patrons.",
        "Invest in infrastructure upgrades to improve operational efficiency and accommodate more tourists.",
        "Secure additional funding to support the opening of a secondary production facility in the rural region.",
        "Implement customer feedback loops for suburban locals to refine product offerings and improve customer satisfaction.",
        "Launch a training program for employees to enhance operational efficiency and visitor experience for tourists.",
        "Explore collaborations with family-oriented community events to create awareness and strengthen the brand locally.",
        "Develop a mentorship program for young staff to ensure leadership continuity and operational stability."
    ]
})
business_data.to_csv('business_plan_data.csv', index=False)

# 2. Marketing Strategy Module Data
marketing_data = pd.DataFrame({
    'Marketing_Budget': [10000, 5000, 20000, 15000, 12000, 25000, 8000, 18000, 30000, 11000],
    'Target_Audience': ['Locals & Domestic Tourists', 'Groups', 'Families', 'Young Adults', 'Families', 'International Tourists', 'Young Adults', 'Seniors', 'Families', 'International Tourists'],
    'Offering_Type': ['Food & Drink', 'Handmade Goods', 'Outdoor Activities', 'Farm Experiences', 'Workshops', 'Tours', 'Festivals', 'Concerts', 'Gardening', 'Arts'],
    'Channel_Preference': ['Social Media', 'Flyers', 'Email', 'Influencers', 'Direct Marketing', 'Social Media', 'Flyers', 'Email', 'Influencers', 'Direct Marketing'],
    'Marketing_Goal': ['Awareness', 'Sales', 'Repeat Visitors', 'Engagement', 'Sales', 'Awareness', 'Engagement', 'Sales', 'Repeat Visitors', 'Awareness'],
    'Strategies': [
        "Leverage social media platforms to highlight food and drink options with engaging content targeting locals and domestic tourists.",
        "Design and distribute visually appealing flyers at local community centers and group gathering spots to boost sales of handmade goods.",
        "Send personalized email campaigns to families with outdoor activity packages and exclusive discounts for repeat bookings.",
        "Collaborate with influencers to create immersive experiences showcasing farm life, targeting young adults interested in unique adventures.",
        "Use direct marketing to promote workshops with hands-on activities for families, focusing on creating a learning environment.",
        "Run targeted social media ads for international tourists, highlighting unique tours with cultural significance and exclusive packages.",
        "Distribute flyers to local colleges and event spaces to promote festivals and engage young adults through peer recommendations.",
        "Send email newsletters to senior communities with details about upcoming concerts and easy booking options.",
        "Partner with influencers to showcase gardening events tailored for families, emphasizing community and sustainability.",
        "Implement direct marketing campaigns for art workshops, targeting international tourists with an interest in creative exploration."
    ]
})
marketing_data.to_csv('marketing_strategy_data.csv', index=False)

# 3. Risk Management Module Data
risk_data = pd.DataFrame({
    'Activity_Type': ['Hayride', 'Farm Tour', 'Petting Zoo', 'Workshop', 'Corn Maze', 'Festival', 'Cooking Class', 'Wine Tasting', 'Horse Riding', 'Photography'],
    'Visitor_Count': [200, 50, 150, 30, 300, 400, 25, 80, 100, 60],
    'Risk_Severity': ['4:Major', '3:Moderate', '3:Moderate', '1:Negligible', '3:Moderate', '4:Major', '3:Moderate', '2:Minor', '4:Major', '1:Negligible'],
    'Risk_Likelihood': ['4:Likely', '3:Moderate', '4:Likely', '1:Remote', '3:Moderate', '3:Moderate', '3:Moderate', '1:Remote', '4:Likely', '2:Unlikely'],
    'Risk_Score': [16, 9, 12, 1, 9, 12, 9, 2, 16, 2],
    'Mitigation_Strategies': ['Regular Inspections', 'Safety Training', 'Strict Hygiene', 'Safety Manual', 'Daily Monitoring', 'First Aid', 'Staff Training', 'Inspection Logs', 'Visitor Limits', 'Signage'],
    'Mitigation_Effectiveness': ['4:Highly Effective', '4:Highly Effective', '4:Highly Effective', '3:Moderately Effective', '3:Moderately Effective', '3:Moderately Effective', '4:Highly Effective', '3:Moderately Effective', '4:Highly Effective', '2:Minimally Effective'],
    'Recommended_Practices': [
        "Increase the frequency of inspections during peak hours to address high visitor volume and ensure equipment safety.",
        "Enhance safety protocols by conducting visitor briefings and regular staff training to reduce the likelihood of incidents.",
        "Strengthen hygiene practices by increasing sanitation frequency and providing additional handwashing stations.",
        "Maintain a detailed safety manual and ensure all attendees are briefed on emergency procedures before workshops.",
        "Introduce additional monitoring measures during peak visitor times, such as hiring temporary staff for crowd management.",
        "Implement a detailed first aid response plan and deploy additional medical personnel during large-scale festivals.",
        "Offer refresher training sessions for staff to improve response times and reduce potential cooking-related incidents.",
        "Schedule routine inspection logs and introduce pre-event safety assessments for wine-tasting activities.",
        "Restrict the number of riders per session and provide safety gear to reduce the likelihood of horseback riding injuries.",
        "Install clear warning signage and ensure equipment is checked before photography workshops involving complex setups."
    ]
})
risk_data.to_csv('risk_management_data.csv', index=False)

# 4. Compliance Check Module Data
compliance_data = pd.DataFrame({
    'Facility_Type': ['Food Stand', 'Petting Zoo', 'Event Space', 'Parking Lot', 'Restroom Facility', 'Campground', 'Trail', 'Cabins', 'Retail Store', 'Playground'],
    'Operation_Capacity': ['20', '10', '60', '50', '2', '15', '50', '3', '30', '12'],
    'Industry_Standard': ['HACCP', 'Local Zoning', 'Fire Safety', 'ADA Compliance', 'Health Standard', 'Local Zoning', 'Fire Safety', 'ADA Compliance', 'HACCP', 'Health Standard'],
    'Recommendations': [
        "Ensure regular HACCP audits and provide staff training on food safety protocols to maintain compliance.",
        "Collaborate with local authorities to stay updated on zoning regulations and conduct periodic compliance checks.",
        "Upgrade fire safety systems, including extinguishers, sprinklers, and exit signage, to meet fire code requirements.",
        "Conduct ADA accessibility assessments periodically and install additional signage to assist visitors with disabilities.",
        "Perform routine inspections of restroom facilities to ensure compliance with health and sanitation standards.",
        "Work with local zoning officials to secure approvals for campground expansions and monitor for updates to regulations.",
        "Install fire safety equipment such as fire extinguishers and clearly marked exits along the trail to achieve compliance.",
        "Verify ADA compliance for cabins by adding accessible entrances and ramps, and periodically review accessibility requirements.",
        "Implement HACCP plans for all retail operations and conduct annual staff certifications to ensure food safety.",
        "Maintain playground equipment through regular inspections and adhere to updated health standards for child safety."
    ]
})
compliance_data.to_csv('compliance_check_data.csv', index=False)

# 5. Impact Assessment Module Data
impact_data = pd.DataFrame({
    'Community_Population': ['4476', '4855', '9862', '1727', '29524', '5480', '20619', '2299', '6994', '28806'],
    'Environmental_KPIs': ['Biodiversity Conservation', 'Carbon Sequestration', 'Land Management', 'Carbon Sequestration', 'Land Management', 'Biodiversity Conservation', 'Land Management', 'Carbon Sequestration', 'Biodiversity Conservation', 'Land Management'],
    'Social_KPIs': ['Community Engagement', 'Fair Labor Practices', 'Cultural Preservation', 'Fair Labor Practices', 'Cultural Preservation', 'Community Engagement', 'Cultural Preservation', 'Fair Labor Practices', 'Community Engagement', 'Cultural Preservation'],
    'Economic_KPIs': ['Job Creation', 'Annual Revenue Generation', 'Economic Impact', 'Job Creation', 'Annual Revenue Generation', 'Economic Impact', 'Job Creation', 'Economic Impact', 'Job Creation', 'Economic Impact'],
    'Impact_Score': [0.8, 0.6, 0.75, 0.4, 0.9, 0.7, 0.85, 0.5, 0.65, 0.88],
    'Impact_Assessment': [
        "High impact achieved through biodiversity conservation and job creation, benefitting a mid-sized community.",
        "Moderate impact with emphasis on carbon sequestration and fair labor practices in a small community.",
        "Significant contribution to land management and cultural preservation, supporting a larger community.",
        "Low overall impact despite focus on carbon sequestration and job creation in a small rural area.",
        "Exceptional performance in land management and revenue generation, driving strong economic benefits for a large community.",
        "Strong impact via biodiversity conservation and community engagement, benefiting a mid-sized population.",
        "Highly effective in land management and job creation, contributing to economic growth in a moderately sized area.",
        "Limited impact, with focus on carbon sequestration and fair labor practices in a small rural area.",
        "Moderate impact achieved through biodiversity conservation and community engagement for a smaller community.",
        "Strong performance in land management and economic impact, benefiting a large, diverse population."
    ]
})
impact_data.to_csv('impact_assessment_data.csv', index=False)
