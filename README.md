# AgritourismAI — AI-Powered Agritourism Chatbot

A production Django web application delivering personalized agritourism 
business guidance through a conversational AI assistant, backed by five 
specialized advisory modules: Business Plan, Marketing Strategy, Risk 
Management, Compliance Check, and Impact Assessment.

🌐 Live: https://www.agritourismai.com

## Overview

Agritourism operators — farms offering u-pick, farm stays, corn mazes, 
ranch tours — face complex questions spanning business planning, liability, 
zoning, and marketing, but rarely have access to affordable expert advice. 
This toolkit delivers domain-specific guidance through a hybrid AI architecture.

## Research Context

Developed as part of an IRB-approved research study on AI-assisted decision 
support for small agritourism operators, with pilot testing at working ranches.

## Architecture

**Hybrid classification + generation pipeline:**

1. **Intent classification** — A fine-tuned BERT model (`bert-base-uncased`) 
   classifies incoming queries into agritourism topic categories
2. **Response generation** — Claude (Anthropic API) generates structured, 
   multi-paragraph advisory responses with a domain-specific system prompt
3. **Five specialized modules** — Business Plan, Marketing Strategy, Risk 
   Management, Compliance Check, and Impact Assessment, each collecting 
   structured inputs via Django forms

## Tech Stack

- **Backend**: Python 3.10, Django 5.1
- **ML**: PyTorch, Hugging Face Transformers (fine-tuned BERT), scikit-learn
- **LLM**: Anthropic Claude API (claude-sonnet-4-6)
- **Deployment**: PythonAnywhere, custom domain

## Setup

```bash
git clone https://github.com/alicexdong/agritourism-ai-toolkit.git
cd agritourism-ai-toolkit
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # add your API keys
python manage.py migrate
python manage.py runserver
```

Note: fine-tuned model weights are not included in this repository due to 
file size. See `agritourism_app/models/` for training scripts.

## Roadmap

- [ ] Retrieval-augmented generation over curated Extension publications
- [ ] Source citations in responses
- [ ] User feedback loop for iterative improvement
