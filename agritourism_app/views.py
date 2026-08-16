from django.shortcuts import render
from .forms import (
    BusinessPlanForm,
    MarketingStrategyForm,
    RiskManagementForm,
    ComplianceCheckForm,
    ImpactAssessmentForm,
)
import torch
import pandas as pd
import numpy as np
from transformers import BertTokenizer, BertForSequenceClassification
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from django.views.decorators.csrf import csrf_exempt
from anthropic import Anthropic

# ---- Fine-tuned BERT classifier, loaded once ----
MODEL_PATH = "/home/alicesnowdong/agritourism_toolkit/agritourism_app/models/fine_tuned_bert"
tokenizer = BertTokenizer.from_pretrained(MODEL_PATH)
model = BertForSequenceClassification.from_pretrained(MODEL_PATH)
model.eval()
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

# ---- Grounding corpus, loaded once at startup ----
CORPUS_PATH = "/home/alicesnowdong/agritourism_toolkit/agritourism_app/models/csv_files/corpus_passages.csv"
corpus_df = pd.read_csv(CORPUS_PATH).fillna("")
_vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=50000)
_corpus_matrix = _vectorizer.fit_transform(corpus_df["passage_text"].astype(str))

RETRIEVAL_MIN_SCORE = 0.05  # below this, treat as out-of-corpus; tune after testing

# Classifier labels are recorded for logging only. Retrieval scope is set by the
# module the user is in, because only training label 0 is agritourism-specific.
CLASS_NAMES = {0: "Agritourism", 1: "General (non-agritourism)", 2: "General (non-agritourism)"}


def classify_query(text):
    """Run the BERT classifier. Returns the predicted class id (recorded, not used for routing)."""
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=128).to(device)
    with torch.no_grad():
        logits = model(**inputs).logits
    return int(torch.argmax(logits, dim=1).item())


def retrieve_passages(user_query, state_hint="CO", k=3):
    """Top-k passages by TF-IDF cosine; prefer the user's state plus national/general sources."""
    sims = cosine_similarity(_vectorizer.transform([user_query]), _corpus_matrix)[0]
    order = np.argsort(sims)[::-1]

    if state_hint:
        allowed = {state_hint.upper(), "US", "GEN"}
        pref = [i for i in order if corpus_df.iloc[i]["state"].upper() in allowed]
        rest = [i for i in order if i not in pref]
        order = list(pref) + list(rest)

    results = []
    for rank, i in enumerate(order[:k]):
        row = corpus_df.iloc[i]
        results.append({
            "rank": rank + 1,
            "text": str(row["passage_text"]),
            "doc_title": str(row["doc_title"]),
            "source_org": str(row["source_org"]),
            "state": str(row["state"]),
            "url": str(row["url"]),
            "score": float(sims[i]),
        })
    return results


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
        if user_input:
            predicted_class = classify_query(user_input)  # recorded, not used for routing
            passages = retrieve_passages(user_input, state_hint="CO", k=3)
            response = get_grounded_response(user_input, "General Agritourism", passages)
            messages.append({"type": "user", "text": user_input})
            messages.append({"type": "bot", "text": response})
    return render(request, 'agritourism_app/base.html', {'messages': messages})


# Business Plan View
def business_plan(request):
    form = BusinessPlanForm()
    response = None
    if request.method == 'POST':
        form = BusinessPlanForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Budget: {input_data['Budget']}, "
                f"Location: {input_data['Location']}, "
                f"Customer: {input_data['Customer']}, "
                f"Marketing Channel: {input_data['Marketing_Channel']}, "
                f"Years in Operation: {input_data['Years_in_Operation']}, "
                f"Business Goal: {input_data['Business_Goal']}"
            )
            passages = retrieve_passages(user_query, state_hint="CO", k=3)
            response = get_grounded_response(user_query, "Business Planning", passages)
    return render(request, 'agritourism_app/business_plan.html', {'form': form, 'response': response})


# Marketing Strategy View
def marketing_strategy(request):
    form = MarketingStrategyForm()
    response = None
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
            passages = retrieve_passages(user_query, state_hint="CO", k=3)
            response = get_grounded_response(user_query, "Marketing Strategy", passages)
    return render(request, 'agritourism_app/marketing_strategy.html', {'form': form, 'response': response})


# Risk Management View
def risk_management(request):
    form = RiskManagementForm()
    response = None
    if request.method == 'POST':
        form = RiskManagementForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Activity Type: {input_data['Activity_Type']}, "
                f"Visitor Count: {input_data['Visitor_Count']}, "
                f"Risk Severity: {input_data['Risk_Severity']}, "
                f"Risk Likelihood: {input_data['Risk_Likelihood']}, "
                f"Risk Score: {input_data['Risk_Score']}, "
                f"Mitigation Strategy: {input_data['Mitigation_Strategy']}, "
                f"Mitigation Effectiveness: {input_data['Mitigation_Effectiveness']}"
            )
            passages = retrieve_passages(user_query, state_hint="CO", k=3)
            response = get_grounded_response(user_query, "Risk Management", passages)
    return render(request, 'agritourism_app/risk_management.html', {'form': form, 'response': response})


# Compliance Check View
def compliance_check(request):
    form = ComplianceCheckForm()
    response = None
    if request.method == 'POST':
        form = ComplianceCheckForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = (
                f"Facility Type: {input_data['Facility_Type']}, "
                f"Operation Capacity: {input_data['Operation_Capacity']}, "
                f"Industry Standard: {input_data['Industry_Standard']}"
            )
            passages = retrieve_passages(user_query, state_hint="CO", k=3)
            response = get_grounded_response(user_query, "Compliance Check", passages)
    return render(request, 'agritourism_app/compliance_check.html', {'form': form, 'response': response})


# Impact Assessment View
def impact_assessment(request):
    form = ImpactAssessmentForm()
    response = None
    if request.method == 'POST':
        form = ImpactAssessmentForm(request.POST)
        if form.is_valid():
            input_data = form.cleaned_data
            user_query = " ".join(f"{k}: {v}" for k, v in input_data.items())
            passages = retrieve_passages(user_query, state_hint="CO", k=3)
            response = get_grounded_response(user_query, "Impact Assessment", passages)
    return render(request, 'agritourism_app/impact_assessment.html', {'form': form, 'response': response})
