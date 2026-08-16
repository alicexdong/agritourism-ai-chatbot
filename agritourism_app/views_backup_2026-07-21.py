from django.shortcuts import render
from .forms import (
    BusinessPlanForm,
    MarketingStrategyForm,
    RiskManagementForm,
    ComplianceCheckForm,
    ImpactAssessmentForm,
)
from agritourism_app.ml_models import (
    predict_business_plan,
    predict_marketing,
    predict_risk,
    predict_compliance,
    predict_impact,
)
import torch
import pandas as pd
import numpy as np
from transformers import BertTokenizer, BertForSequenceClassification
from sklearn.metrics.pairwise import cosine_similarity

from django.views.decorators.csrf import csrf_exempt
from anthropic import Anthropic
# Load the fine-tuned model and tokenizer
MODEL_PATH = "/home/alicesnowdong/agritourism_toolkit/agritourism_app/models/fine_tuned_bert"
tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()  # Set the model to evaluation mode

# Move model to GPU if available
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

# Generic response fetcher. Retrieves the most appropriate response from the dataset based on predicted class and user query.
def get_response_from_dataset(predicted_class, user_input):
    # Load dataset
    combined_dataset = pd.read_csv(
        '/home/alicesnowdong/agritourism_toolkit/agritourism_app/models/csv_files/combined_dataset.csv'
    )
    # Filter dataset by predicted class
    filtered_responses = combined_dataset[combined_dataset['label'] == predicted_class]
    # Handle cases where no matching responses exist
    if filtered_responses.empty:
        return "I couldn't find detailed information. Could you rephrase your question?"
    # Generate user embedding
    user_inputs = tokenizer(user_input, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)
    with torch.no_grad():
        user_embedding = model.bert.embeddings.word_embeddings(user_inputs['input_ids'][0]).mean(dim=0).cpu().numpy()
    # Generate user embeddings
    response_embeddings = []
    responses = filtered_responses['answer'].tolist()
    for response in responses:
        response_inputs = tokenizer(response, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)
        with torch.no_grad():
            response_embedding = model.bert.embeddings.word_embeddings(response_inputs['input_ids'][0]).mean(dim=0).cpu().numpy()
        response_embeddings.append(response_embedding)
    # Compute similarity scores
    similarity_scores = cosine_similarity([user_embedding], response_embeddings)
    return responses[np.argmax(similarity_scores)]

# AI-powered response generator using Claude
def get_grounded_response(user_input, module_name, passages):
    client = Anthropic()

    usable = [p for p in passages if p["score"] >= RETRIEVAL_MIN_SCORE]
    if usable:
        context_block = "\n\n".join(
            f"[Source {p['rank']}: {p['doc_title']} ({p['source_org']}, {p['state']})]\n{p['text']}"
            for p in usable
        )
        coverage_note = ""
    else:
        context_block = "(No sufficiently relevant sources were found in the knowledge base for this question.)"
        coverage_note = "The knowledge base does not cover this question well; follow Rule 2 strictly."

    system_prompt = f"""You are the CSU Extension AI-Powered Agritourism Chatbot, advising farm and ranch operators.

You are given reference passages from a curated corpus of Extension publications, state guidance, and program documents. {coverage_note}

Rules:
1. Ground your answer in the provided sources and cite them inline as (Source 1), (Source 2).
2. If the sources do not cover the question, say so explicitly, give only general guidance, and direct the user to their state Extension office or the relevant agency. Do not invent regulations, statutes, or program details.
3. For liability, insurance, legal, or compliance topics: state which state the guidance applies to. If the user's state is unknown or uncovered, say the answer varies by state and must be confirmed with their state Extension office or department of agriculture.
4. Structure: direct answer; relevant context; concrete next steps; what to verify with local authorities or professionals.
5. Warm, professional tone for farmers and ranchers. Specific, not vague.

Topic area: {module_name}.

Reference passages:
{context_block}"""

    try:
        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1500,
            system=system_prompt,
            messages=[{"role": "user", "content": user_input}],
        )
        answer = message.content[0].text
        if usable:
            footer = "\n".join(
                f"Source {p['rank']}: {p['doc_title']} - {p['source_org']}" + (f" ({p['url']})" if p["url"] else "")
                for p in usable
            )
            answer = f"{answer}\n\n---\nSources consulted:\n{footer}"
        return answer
    except Exception as e:
        return ("I'm sorry, I'm having trouble generating a detailed response right now. "
                "Please try again in a moment. (Error: " + str(e) + ")")

# Homepage
def home(request):
    return render(request, 'agritourism_app/base.html')

# Chatbot View
def chatbot(request):
    messages = []
    if request.method == 'POST':
        user_input = request.POST.get('user_input')
        # Process user input and generate bot response
        if user_input:
            # Tokenize user input
            inputs = tokenizer(user_input, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)  # Move to GPU if available
            # Move inputs to GPU if available
            if torch.cuda.is_available():
                inputs = {key: value.to("cuda") for key, value in inputs.items()}
                model.to("cuda")

            # Generate embeddings
            try:
                with torch.no_grad():
                    outputs = model(**inputs)
                    logits = outputs.logits
                    predicted_class = torch.argmax(logits, dim=1).item()

                # Retrieve response using similarity matching
                response = get_ai_response(user_input, "general agritourism")
            
            except KeyError as e:
                response = f"Error: {e}. Ensure inputs are tokenized correctly."
            
            ## Map prediction to a response
            #response_map = {
                #0: "Here's some advice...",
                #1: "You might find these helpful...",
                #2: "Here's what you can do...",
            #}
            #bot_response = response_map.get(predicted_class, "I'm not sure how to help with that. Can you rephrase?")

            # Append conversation to messages
            messages.append({"type": "user", "text": user_input})
            messages.append({"type": "bot", "text": response})

    return render(request, 'agritourism_app/base.html', {'messages': messages})

# Business Plan View
def business_plan(request):
    form = BusinessPlanForm()
    response = None  # Initialize response to None

    if request.method == 'POST':
        form = BusinessPlanForm(request.POST)
        if form.is_valid():
            # Gather input data for prediction
            input_data = form.cleaned_data
            user_query = (
                f"Budget: {input_data['Budget']}, "
                f"Location: {input_data['Location']}, "
                f"Customer: {input_data['Customer']}, "
                f"Marketing Channel: {input_data['Marketing_Channel']}, "
                f"Years in Operation: {input_data['Years_in_Operation']}, "
                f"Business Goal: {input_data['Business_Goal']}"
            )
            # Tokenize user query
            inputs = tokenizer(user_query, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)

            # Generate prediction
            with torch.no_grad():
                outputs = model(**inputs)
                logits = outputs.logits
                predicted_class = torch.argmax(logits, dim=1).item()

            # Retrieve response using similarity matching
            response = get_ai_response(user_query, "agritourism advice")

    return render(request, 'agritourism_app/business_plan.html', {'form': form, 'response': response})

# Marketing Strategy View
def marketing_strategy(request):
    form = MarketingStrategyForm()
    response = None  # Initialize response to None
    
    if request.method == 'POST':
        form = MarketingStrategyForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Marketing Budget: {input_data['Marketing_Budget']}, "
                f"Target Audience: {input_data['Target_Audience']}, "
                f"Offering Type: {input_data['Offering_Type']}, "
                f"Channel Preference: {input_data['Channel_Preference']}, "
                f"Marketing Goal: {input_data['Marketing_Goal']}"
            )
            # Tokenize user query
            inputs = tokenizer(user_query, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)
            
            # Generate prediction
            with torch.no_grad():
                outputs = model(**inputs)
                logits = outputs.logits
                predicted_class = torch.argmax(logits, dim=1).item()

            # Retrieve response using similarity matching
            response = get_ai_response(user_query, "agritourism advice")

    return render(request, 'agritourism_app/marketing_strategy.html', {'form': form, 'response': response})

# Risk Management View
def risk_management(request):
    form = RiskManagementForm()
    response = None  # Initialize response to None

    if request.method == 'POST':
        form = RiskManagementForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Activity Type: {input_data['Activity_Type']}, "
                f"Visitor Count: {input_data['Visitor_Count']}, "
                f"Risk Serverity: {input_data['Risk_Serverity']}, "
                f"Risk Likelihood: {input_data['Risk_Likelihood']}, "
                f"Risk Score: {input_data['Risk_Score']}, "
                f"Mitigation Strategy: {input_data['Mitigation_Strategy']}, "
                f"Mitigation Effectiveness: {input_data['Mitigation_Effectiveness']}"
            )
            # Tokenize user query
            inputs = tokenizer(user_query, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)

            # Generate prediction
            with torch.no_grad():
                outputs = model(**inputs)
                logits = outputs.logits
                predicted_class = torch.argmax(logits, dim=1).item()

            # Retrieve response using similarity matching
            response = get_ai_response(user_query, "agritourism advice")

    return render(request, 'agritourism_app/risk_management.html', {'form': form, 'response': response})

# Compliance Check View
def compliance_check(request):
    form = ComplianceCheckForm()
    response = None  # Initialize response to None

    if request.method == 'POST':
        form = ComplianceCheckForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Facility Type: {input_data['Facility_Type']}, "
                f"Operation Capacity: {input_data['Operation_Capacity']}, "
                f"Industry Standard: {input_data['Industry_Standard']}"
            )
            # Tokenize user query
            inputs = tokenizer(user_query, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)

            # Generate prediction
            with torch.no_grad():
                outputs = model(**inputs)
                logits = outputs.logits
                predicted_class = torch.argmax(logits, dim=1).item()

            # Retrieve response using similarity matching
            response = get_ai_response(user_query, "agritourism advice")

    return render(request, 'agritourism_app/compliance_check.html', {'form': form, 'response': response})

# Impact Assessment View
def impact_assessment(request):
    form = ImpactAssessmentForm()
    response = None  # Initialize response to None

    if request.method == 'POST':
        form = ImpactAssessmentForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Community Population: {input_data['Community_Population']}, "
                f"Environmental KPIs: {input_data['Environmental_KPIs']}, "
                f"Social KPIs: {input_data['Social_KPIs']}, "
                f"Economic KPIs: {input_data['Economic_KPIs']}"
            )
            # Tokenize user query
            inputs = tokenizer(user_query, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)

            # Generate prediction
            with torch.no_grad():
                outputs = model(**inputs)
                logits = outputs.logits
                predicted_class = torch.argmax(logits, dim=1).item()

            # Retrieve response using similarity matching
            response = get_ai_response(user_query, "agritourism advice")

    return render(request, 'agritourism_app/impact_assessment.html', {'form': form, 'response': response})

