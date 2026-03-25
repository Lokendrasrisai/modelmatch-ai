
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
from src.recommender import recommend_models
from src.ui_helpers import inject_css

st.set_page_config(page_title="ModelMatch AI", layout="wide")
st.markdown(inject_css(), unsafe_allow_html=True)

st.markdown(
    '''
    <div class="hero">
      <h1>ModelMatch AI</h1>
      <p>
        A portfolio-grade intelligent model recommendation system that turns project requirements into ranked
        ML algorithm suggestions, evaluation guidance, baseline strategy, and experiment planning.
      </p>
    </div>
    ''',
    unsafe_allow_html=True
)

left, right = st.columns([1.05, 0.95])

with left:
    st.markdown("### Project Profile")
    domain = st.selectbox("Domain / Segment", ["Healthcare", "Finance", "Retail", "Manufacturing", "Geospatial", "Education", "General Research"])
    problem_type = st.selectbox("Problem Type", ["Classification", "Regression", "Clustering / Segmentation"])
    modality = st.selectbox("Primary Data Modality", ["Tabular", "Text", "Image", "Time Series", "Multimodal"])
    objective = st.selectbox("Main Goal", ["Production Deployment", "Fast Baseline", "Research / Benchmarking"])
    dataset_size = st.selectbox("Dataset Size", ["Small", "Medium", "Large"])
    feature_count = st.selectbox("Feature Count", ["Low", "Medium", "High", "Very High"])
    categorical_share = st.selectbox("Categorical Feature Share", ["Low", "Medium", "High", "Very High"])
    class_imbalance = st.selectbox("Class Imbalance", ["None", "Moderate", "Severe"])
    missing_values = st.selectbox("Missing Values", ["Low", "Medium", "High"])
    noise_level = st.selectbox("Noise Level", ["Low", "Medium", "High", "Very High"])
    interpretability = st.selectbox("Interpretability Need", ["Low", "Medium", "High"])
    latency = st.selectbox("Latency Requirement", ["Flexible", "Moderate", "Strict"])

    profile = {
        "domain": domain,
        "problem_type": problem_type,
        "modality": modality,
        "objective": objective,
        "dataset_size": dataset_size,
        "feature_count": feature_count,
        "categorical_share": categorical_share,
        "class_imbalance": class_imbalance,
        "missing_values": missing_values,
        "noise_level": noise_level,
        "interpretability": interpretability,
        "latency": latency,
    }

    run = st.button("Recommend Best Models", use_container_width=True)

with right:
    st.markdown("### What this system decides")
    st.markdown(
        '''
        <div class="mini-card">
        <div class="section-title">Inputs it considers</div>
        domain, problem type, modality, scale, interpretability, latency, noise, missingness, imbalance, and project objective.
        </div>
        ''',
        unsafe_allow_html=True
    )
    st.markdown(
        '''
        <div class="mini-card">
        <div class="section-title">Outputs it generates</div>
        ranked algorithm recommendations, baseline models, metric guidance, key caveats, and a practical experiment roadmap.
        </div>
        ''',
        unsafe_allow_html=True
    )

if run:
    result = recommend_models(profile)

    st.markdown("## Ranked Recommendations")
    cols = st.columns(2)
    for idx, rec in enumerate(result["recommendations"]):
        with cols[idx % 2]:
            reasons = "".join([f"<li>{r}</li>" for r in rec["fit_reasons"]]) or "<li>general match to your project profile</li>"
            strengths = "".join([f"<li>{s}</li>" for s in rec["strengths"]])
            caveats = "".join([f"<li>{c}</li>" for c in rec["caveats"]])

            st.markdown(
                f'''
                <div class="rec-card">
                  <div class="score-badge">Match Score: {rec["score"]}</div>
                  <div class="section-title">{rec["model"]}</div>
                  <b>Why it fits</b>
                  <ul>{reasons}</ul>
                  <b>Strengths</b>
                  <ul>{strengths}</ul>
                  <b>Watch-outs</b>
                  <ul>{caveats}</ul>
                </div>
                ''',
                unsafe_allow_html=True
            )

    st.markdown("## Experiment Strategy")
    a, b, c = st.columns(3)

    with a:
        st.markdown("### Baselines to Start With")
        for item in result["baselines"]:
            st.write(f"- {item}")

    with b:
        st.markdown("### Metrics to Track")
        for item in result["metrics"]:
            st.write(f"- {item}")

    with c:
        st.markdown("### Risk Flags")
        for item in result["risks"]:
            st.write(f"- {item}")

    st.markdown("### Suggested Roadmap")
    for step in result["roadmap"]:
        st.write(f"- {step}")

    export_df = pd.DataFrame(result["recommendations"])
    st.download_button(
        "Download Recommendations CSV",
        data=export_df.to_csv(index=False),
        file_name="model_recommendations.csv",
        mime="text/csv",
        use_container_width=True
    )

else:
    st.info("Fill in the project profile and click 'Recommend Best Models' to generate ranked suggestions.")
