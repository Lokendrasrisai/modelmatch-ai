
# ModelMatch AI

ModelMatch AI is a portfolio-grade intelligent recommendation system that asks a user about:
- domain and use case
- prediction or research goal
- data modality
- dataset size
- feature count
- class imbalance
- interpretability needs
- latency requirements
- missing data and noise
- preferred evaluation metrics

Then it automatically recommends the most suitable machine learning models, baselines, and evaluation strategy.

## Why this project is strong

It is not just a static rule page. It is a decision-support product for AI practitioners:
- collects structured project requirements
- reasons over constraints
- ranks algorithms
- explains why each model fits
- suggests metrics, baselines, and next steps
- presents everything in a polished dashboard

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Main features

- interactive ML questionnaire
- ranked model recommendations
- explanation engine
- baseline model suggestions
- metric recommendations
- risk flags and caveats
- experiment roadmap
- portfolio-grade UI

## Files

- `app/streamlit_app.py`
- `src/recommender.py`
- `src/knowledge_base.py`
- `src/ui_helpers.py`
