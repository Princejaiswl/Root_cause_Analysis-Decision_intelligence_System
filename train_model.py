# ==========================================================
# AI Incident Management Platform
# Industry-Level Training Pipeline
#
# written by : Prince Jaiswal
# ==========================================================

import os
import time
import warnings
import joblib
import mlflow
import mlflow.sklearn
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

from mlflow.models.signature import infer_signature
from sklearn.model_selection import (
    train_test_split,
    RandomizedSearchCV
)

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)

from sklearn.linear_model import LogisticRegression

from sklearn.ensemble import (
    RandomForestClassifier,
    ExtraTreesClassifier,
    HistGradientBoostingClassifier
)

from xgboost import XGBClassifier
from lightgbm import LGBMClassifier

warnings.filterwarnings("ignore")

# ==========================================================
# MLflow Configuration
# ==========================================================

MLFLOW_URI = "http://mlflow:5000"
EXPERIMENT_NAME = "AI Incident Failure Prediction"

mlflow.set_tracking_uri(MLFLOW_URI)
mlflow.set_experiment(EXPERIMENT_NAME)

# ==========================================================
# Dataset Configuration
# ==========================================================

DATASET = "incident_dataset.csv"

TARGET = "failure"

FEATURES = [
    "cpu",
    "memory",
    "disk_usage",
    "latency",
    "db_latency",
    "request_rate",
    "error_rate"
]

MODEL_NAME = "FailureModel"

# ==========================================================
# Helper Functions
# ==========================================================

def validate_dataset(df):

    print("\nValidating dataset...")

    missing = []

    for col in FEATURES:

        if col not in df.columns:
            missing.append(col)

    if TARGET not in df.columns:
        missing.append(TARGET)

    if missing:
        raise Exception(
            f"Missing Columns : {missing}"
        )

    print("Dataset validation successful")


def load_dataset():

    print("\nLoading dataset...")

    df = pd.read_csv(DATASET)

    validate_dataset(df)

    df = df.drop_duplicates()

    df = df.fillna(df.median(numeric_only=True))

    return df


# ==========================================================
# Load Dataset
# ==========================================================

df = load_dataset()

print(f"\nDataset Shape : {df.shape}")

X = df[FEATURES]

y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ==========================================================
# Model Definitions
# ==========================================================

models = {

    "LogisticRegression": LogisticRegression(
        max_iter=1000,
        random_state=42
    ),

    "RandomForest": RandomForestClassifier(
        random_state=42
    ),

    "ExtraTrees": ExtraTreesClassifier(
        random_state=42
    ),

    "HistGradientBoosting": HistGradientBoostingClassifier(
        random_state=42
    ),

    "XGBoost": XGBClassifier(
        random_state=42,
        eval_metric="logloss"
    ),

    "LightGBM": LGBMClassifier(
        random_state=42,
        verbose=-1
    )

}

# ==========================================================
# Hyperparameter Search Space
# ==========================================================

param_grid = {

    "RandomForest": {

        "n_estimators":[100,200,300],

        "max_depth":[5,10,20,None],

        "min_samples_split":[2,5,10]

    },

    "XGBoost": {

        "n_estimators":[100,200],

        "max_depth":[3,5,8],

        "learning_rate":[0.01,0.05,0.1]

    },

    "LightGBM": {

        "n_estimators":[100,200],

        "learning_rate":[0.01,0.05,0.1]

    }

}

# ==========================================================
# Best Model Variables
# ==========================================================

best_model = None

best_name = ""

best_f1 = -1

best_accuracy = -1








# ==========================================================
# Training Pipeline
# ==========================================================

print("\n" + "=" * 60)
print("Starting Model Training...")
print("=" * 60)

results = []

for name, model in models.items():

    print(f"\nTraining {name}...")

    start_time = time.time()

    # ------------------------------------------------------
    # Hyperparameter Tuning (Only for selected models)
    # ------------------------------------------------------

    if name in param_grid:

        search = RandomizedSearchCV(
            estimator=model,
            param_distributions=param_grid[name],
            n_iter=5,
            cv=3,
            scoring="f1",
            random_state=42,
            n_jobs=-1
        )

        search.fit(X_train, y_train)

        model = search.best_estimator_

        print("Best Parameters:", search.best_params_)

    else:

        model.fit(X_train, y_train)

    # ------------------------------------------------------
    # Prediction
    # ------------------------------------------------------

    predictions = model.predict(X_test)

    probabilities = None

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(X_test)[:, 1]

    training_time = round(time.time() - start_time, 2)

    # ------------------------------------------------------
    # Metrics
    # ------------------------------------------------------

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test,
        predictions,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        zero_division=0
    )

    roc_auc = 0

    if probabilities is not None:

        roc_auc = roc_auc_score(
            y_test,
            probabilities
        )

    print(f"Accuracy : {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1 Score : {f1:.4f}")
    print(f"ROC AUC  : {roc_auc:.4f}")

    # ------------------------------------------------------
    # MLflow Logging
    # ------------------------------------------------------

    with mlflow.start_run(run_name=name):

        mlflow.log_param(
            "model",
            name
        )

        if name in param_grid:

            for key, value in model.get_params().items():

                if isinstance(
                    value,
                    (int, float, str, bool)
                ):

                    mlflow.log_param(
                        key,
                        value
                    )

        mlflow.log_metric(
            "accuracy",
            accuracy
        )

        mlflow.log_metric(
            "precision",
            precision
        )

        mlflow.log_metric(
            "recall",
            recall
        )

        mlflow.log_metric(
            "f1_score",
            f1
        )

        mlflow.log_metric(
            "roc_auc",
            roc_auc
        )

        mlflow.log_metric(
            "training_time",
            training_time
        )

        signature = infer_signature(
            X_train,
            model.predict(X_train)
        )

        mlflow.sklearn.log_model(
            sk_model=model,
            artifact_path="model",
            signature=signature
        )

        # --------------------------------------------------
        # Confusion Matrix
        # --------------------------------------------------

        cm = confusion_matrix(
            y_test,
            predictions
        )

        disp = ConfusionMatrixDisplay(
            confusion_matrix=cm
        )

        disp.plot()

        plt.title(name)

        image_name = f"{name}_confusion_matrix.png"

        plt.savefig(image_name)

        plt.close()

        mlflow.log_artifact(image_name)

        os.remove(image_name)

        # --------------------------------------------------
        # Classification Report
        # --------------------------------------------------

        report = classification_report(
            y_test,
            predictions
        )

        report_name = f"{name}_report.txt"

        with open(report_name, "w") as f:

            f.write(report)

        mlflow.log_artifact(report_name)

        os.remove(report_name)

    # ------------------------------------------------------
    # Save Result
    # ------------------------------------------------------

    results.append({

        "Model": name,

        "Accuracy": accuracy,

        "Precision": precision,

        "Recall": recall,

        "F1": f1,

        "ROC_AUC": roc_auc,

        "Training_Time": training_time

    })

    if f1 > best_f1:

        best_f1 = f1

        best_accuracy = accuracy

        best_name = name

        best_model = model





# ==========================================================
# Model Comparison
# ==========================================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="F1",
    ascending=False
)

print("\n")
print("=" * 80)
print("MODEL COMPARISON")
print("=" * 80)
print(results_df.to_string(index=False))
print("=" * 80)

# ==========================================================
# Save Best Model
# ==========================================================

print(f"\nBest Model : {best_name}")
print(f"Best F1    : {best_f1:.4f}")

joblib.dump(
    best_model,
    "model.pkl"
)

print("\nModel saved as model.pkl")

# ==========================================================
# Register Model in MLflow
# ==========================================================

print("\nRegistering model in MLflow...")

with mlflow.start_run(run_name="Best_Model"):

    signature = infer_signature(
        X_train,
        best_model.predict(X_train)
    )

    model_info = mlflow.sklearn.log_model(
        sk_model=best_model,
        artifact_path="model",
        signature=signature,
        registered_model_name=MODEL_NAME
    )

    mlflow.log_param(
        "Best_Model",
        best_name
    )

    mlflow.log_metric(
        "Best_F1",
        best_f1
    )

    mlflow.log_metric(
        "Best_Accuracy",
        best_accuracy
    )

print("Model Registered Successfully")

# ==========================================================
# Feature Importance
# ==========================================================

print("\nSaving Feature Importance...")

if hasattr(best_model, "feature_importances_"):

    importance = pd.Series(
        best_model.feature_importances_,
        index=FEATURES
    )

    importance = importance.sort_values()

    plt.figure(figsize=(8,5))

    importance.plot(
        kind="barh"
    )

    plt.title(
        f"{best_name} Feature Importance"
    )

    plt.tight_layout()

    plt.savefig(
        "feature_importance.png"
    )

    plt.close()

    print("Feature Importance Saved")

else:

    print("Selected model doesn't support feature importance.")

# ==========================================================
# Training Summary
# ==========================================================

print("\n")
print("=" * 80)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 80)

print(f"Best Model      : {best_name}")
print(f"Best Accuracy   : {best_accuracy:.4f}")
print(f"Best F1 Score   : {best_f1:.4f}")
print(f"MLflow Model    : {MODEL_NAME}")
print("Saved Model     : model.pkl")
print("=" * 80)
