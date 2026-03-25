
from src.knowledge_base import MODEL_CATALOG, METRIC_GUIDANCE, BASELINE_MAP

def _score_model(model, profile):
    score = 0
    reasons = []

    problem_type = profile["problem_type"]
    modality = profile["modality"]
    dataset_size = profile["dataset_size"]
    interpretability = profile["interpretability"]
    latency = profile["latency"]
    class_imbalance = profile["class_imbalance"]
    feature_count = profile["feature_count"]
    categorical_share = profile["categorical_share"]
    noise_level = profile["noise_level"]
    objective = profile["objective"]

    name = model["name"].lower()
    best_for = set(model["best_for"])

    if modality == "Tabular":
        if "tabular" in best_for:
            score += 22
            reasons.append("well matched to structured tabular data")
        if categorical_share in ["High", "Very High"] and "categorical_heavy" in best_for:
            score += 14
            reasons.append("strong fit for categorical-heavy datasets")

    if modality == "Text":
        if "text" in best_for or "language" in best_for or "semantic_tasks" in best_for:
            score += 28
            reasons.append("designed for language understanding tasks")

    if modality == "Image":
        if "image" in best_for or "representation_learning" in best_for:
            score += 28
            reasons.append("strong fit for image and spatial signals")

    if modality == "Time Series":
        if "time_series" in best_for or "sequence_data" in best_for or "tabularized_sequence" in best_for:
            score += 26
            reasons.append("aligned with temporal pattern modeling")

    if modality == "Multimodal":
        if "semantic_tasks" in best_for or "representation_learning" in best_for or "tabular" in best_for:
            score += 14
            reasons.append("can be part of a strong multimodal stack")

    if problem_type == "Classification":
        if model["family"] in ["classification", "classification_regression", "vision", "nlp_multimodal", "time_series_sequence", "time_series_tabular"]:
            score += 12

    if problem_type == "Regression":
        if model["family"] in ["regression", "classification_regression", "time_series_tabular"]:
            score += 12

    if problem_type == "Clustering / Segmentation":
        if model["family"] == "clustering":
            score += 32
            reasons.append("directly suited for unsupervised segmentation")

    if dataset_size == "Small":
        if "small_data" in best_for:
            score += 15
            reasons.append("works well with smaller datasets")
        if "large_data" in best_for:
            score -= 4

    if dataset_size == "Medium":
        if "medium_data" in best_for or "medium_large_data" in best_for:
            score += 10

    if dataset_size == "Large":
        if "large_data" in best_for or "medium_large_data" in best_for:
            score += 15
            reasons.append("scales better for larger datasets")

    if interpretability == "High":
        if "interpretable" in " ".join(model["strengths"]).lower():
            score += 16
            reasons.append("supports interpretability requirements")
        elif "transformer" in name or "cnn" in name:
            score -= 8

    if latency == "Strict":
        if "fast" in " ".join(model["strengths"]).lower() or "speed" in best_for:
            score += 11
            reasons.append("supports faster inference and iteration")
        elif "transformer" in name or "lstm" in name:
            score -= 6

    if class_imbalance == "Severe":
        if "boosting" in name or "xgboost" in name or "lightgbm" in name or "catboost" in name:
            score += 9
            reasons.append("good candidate when tuned for imbalanced data")
        if "accuracy" in objective.lower():
            score -= 3

    if feature_count in ["High", "Very High"]:
        if "high_feature_count" in best_for:
            score += 10
            reasons.append("handles high-dimensional feature spaces well")

    if noise_level in ["High", "Very High"]:
        if "noisy_data" in best_for or "robust" in " ".join(model["strengths"]).lower():
            score += 8
            reasons.append("relatively robust to noisy signal")

    if objective == "Research / Benchmarking":
        if "transformer" in name or "cnn" in name or "xgboost" in name or "lightgbm" in name:
            score += 6

    if objective == "Fast Baseline":
        if "baseline" in " ".join(model["strengths"]).lower():
            score += 10

    if objective == "Production Deployment":
        if "fast" in " ".join(model["strengths"]).lower() or "speed" in best_for:
            score += 8

    caveats = model["limits"]
    return score, reasons, caveats


def recommend_models(profile):
    scored = []
    for model in MODEL_CATALOG:
        score, reasons, caveats = _score_model(model, profile)
        scored.append({
            "model": model["name"],
            "score": score,
            "fit_reasons": reasons[:4],
            "caveats": caveats[:2],
            "strengths": model["strengths"][:4],
        })

    scored = sorted(scored, key=lambda x: x["score"], reverse=True)

    metrics = suggest_metrics(profile)
    baselines = suggest_baselines(profile)
    risks = build_risk_flags(profile)
    roadmap = build_experiment_roadmap(profile, scored[:3])

    return {
        "recommendations": scored[:5],
        "metrics": metrics,
        "baselines": baselines,
        "risks": risks,
        "roadmap": roadmap,
    }


def suggest_metrics(profile):
    pt = profile["problem_type"]
    if pt == "Classification":
        metrics = METRIC_GUIDANCE["classification"][:]
        if profile["class_imbalance"] in ["Moderate", "Severe"]:
            metrics = ["Precision", "Recall", "F1-score", "PR-AUC", "ROC-AUC"]
        return metrics
    if pt == "Regression":
        return METRIC_GUIDANCE["regression"]
    if pt == "Clustering / Segmentation":
        return METRIC_GUIDANCE["clustering"]
    return ["Task-specific evaluation"]


def suggest_baselines(profile):
    modality = profile["modality"]
    pt = profile["problem_type"]

    if modality == "Text":
        return BASELINE_MAP["text"]
    if modality == "Image":
        return BASELINE_MAP["image"]
    if modality == "Time Series":
        return BASELINE_MAP["time_series"]
    if pt == "Clustering / Segmentation":
        return BASELINE_MAP["unsupervised"]
    if pt == "Regression":
        return BASELINE_MAP["regression"]
    return BASELINE_MAP["classification"]


def build_risk_flags(profile):
    risks = []
    if profile["dataset_size"] == "Small" and profile["modality"] in ["Image", "Text"]:
        risks.append("Model complexity may exceed dataset size. Consider transfer learning or simpler baselines first.")
    if profile["class_imbalance"] == "Severe":
        risks.append("Use stratified validation, class weighting, threshold tuning, and PR-AUC-focused evaluation.")
    if profile["missing_values"] == "High":
        risks.append("Plan imputation, missingness indicators, and leakage-safe preprocessing.")
    if profile["interpretability"] == "High":
        risks.append("Favor explainable baselines before black-box models.")
    if profile["latency"] == "Strict":
        risks.append("Benchmark inference latency early, not only offline accuracy.")
    if not risks:
        risks.append("No major structural red flags detected. Start with strong baselines and iterate carefully.")
    return risks


def build_experiment_roadmap(profile, top_models):
    top_names = [m["model"] for m in top_models]
    return [
        f"Start with {', '.join(suggest_baselines(profile))} as benchmarking baselines.",
        f"Evaluate top candidates: {', '.join(top_names)}.",
        "Use a leakage-safe validation strategy aligned with your data split and business setting.",
        f"Track key metrics: {', '.join(suggest_metrics(profile)[:4])}.",
        "Compare performance, interpretability, latency, and operational complexity before choosing the final model."
    ]
