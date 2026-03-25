
MODEL_CATALOG = [
    {
        "name": "Logistic Regression",
        "family": "classification",
        "strengths": ["strong baseline", "interpretable", "fast", "works well on tabular data"],
        "best_for": ["tabular", "small_data", "high_interpretability", "fast_iteration"],
        "limits": ["may underfit complex nonlinear patterns"],
    },
    {
        "name": "Random Forest",
        "family": "classification_regression",
        "strengths": ["robust baseline", "handles nonlinear relations", "works with missingness after simple imputation", "feature importance"],
        "best_for": ["tabular", "medium_data", "noisy_data", "mixed_signal"],
        "limits": ["less efficient on very large data", "not ideal for strict low-latency production"],
    },
    {
        "name": "XGBoost / Gradient Boosting",
        "family": "classification_regression",
        "strengths": ["excellent tabular performance", "handles nonlinear interactions", "strong on structured data"],
        "best_for": ["tabular", "medium_large_data", "high_accuracy", "feature_interactions"],
        "limits": ["needs tuning", "less interpretable than linear models"],
    },
    {
        "name": "LightGBM",
        "family": "classification_regression",
        "strengths": ["fast boosting", "strong on large structured data", "handles many features efficiently"],
        "best_for": ["tabular", "large_data", "high_feature_count", "speed"],
        "limits": ["can be sensitive to tuning and leakage"],
    },
    {
        "name": "Linear Regression / Elastic Net",
        "family": "regression",
        "strengths": ["interpretable", "fast", "great baseline", "good with linear signal"],
        "best_for": ["regression", "small_data", "high_interpretability", "fast_iteration"],
        "limits": ["misses nonlinear relationships"],
    },
    {
        "name": "Support Vector Machine",
        "family": "classification_regression",
        "strengths": ["effective on smaller datasets", "works in high-dimensional spaces"],
        "best_for": ["small_data", "high_feature_count", "clean_data"],
        "limits": ["scales poorly to large datasets", "limited interpretability"],
    },
    {
        "name": "CatBoost",
        "family": "classification_regression",
        "strengths": ["strong on categorical/tabular data", "less preprocessing for categorical variables"],
        "best_for": ["tabular", "categorical_heavy", "medium_large_data"],
        "limits": ["can still need careful tuning"],
    },
    {
        "name": "CNN / Vision Backbone",
        "family": "vision",
        "strengths": ["strong for images", "spatial feature learning", "transfer learning ready"],
        "best_for": ["image", "large_data", "representation_learning"],
        "limits": ["needs compute and image-specific pipelines"],
    },
    {
        "name": "Transformer / BERT-style Model",
        "family": "nlp_multimodal",
        "strengths": ["excellent for text", "context modeling", "transfer learning"],
        "best_for": ["text", "language", "semantic_tasks"],
        "limits": ["higher compute", "needs careful fine-tuning"],
    },
    {
        "name": "LSTM / GRU",
        "family": "time_series_sequence",
        "strengths": ["sequence modeling", "temporal dependencies"],
        "best_for": ["time_series", "sequence_data", "medium_large_data"],
        "limits": ["may be beaten by modern transformers or gradient boosting on some tasks"],
    },
    {
        "name": "Temporal XGBoost Features",
        "family": "time_series_tabular",
        "strengths": ["strong baseline for time series with lag features", "tabular simplicity", "fast iteration"],
        "best_for": ["time_series", "tabularized_sequence", "small_medium_data"],
        "limits": ["depends on good feature engineering"],
    },
    {
        "name": "K-Means / HDBSCAN",
        "family": "clustering",
        "strengths": ["useful for segmentation and unsupervised discovery"],
        "best_for": ["unsupervised", "segmentation", "exploration"],
        "limits": ["not for supervised prediction"],
    }
]

METRIC_GUIDANCE = {
    "classification": ["Accuracy", "Precision", "Recall", "F1-score", "ROC-AUC", "PR-AUC"],
    "regression": ["MAE", "RMSE", "R²", "MAPE"],
    "clustering": ["Silhouette Score", "Davies-Bouldin Index", "Cluster Stability"],
    "ranking": ["MAP", "NDCG", "MRR"],
}

BASELINE_MAP = {
    "classification": ["Logistic Regression", "Random Forest"],
    "regression": ["Linear Regression / Elastic Net", "Random Forest"],
    "time_series": ["Temporal XGBoost Features", "Linear Regression / Elastic Net"],
    "text": ["Logistic Regression", "Transformer / BERT-style Model"],
    "image": ["CNN / Vision Backbone"],
    "unsupervised": ["K-Means / HDBSCAN"],
}
