"""Entrainement du modele de fraude pour Azure ML et execution locale."""

import argparse

import mlflow
import mlflow.sklearn
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split


parser = argparse.ArgumentParser()

parser.add_argument("--data", type=str, required=True)
parser.add_argument("--n_estimators", type=int, default=300)
parser.add_argument("--max_depth", type=int, default=12)
parser.add_argument("--sortie_modele", type=str, default=None)
parser.add_argument("--nom_registre", type=str, default=None)

args = parser.parse_args()

# Chargement des donnees
df = pd.read_csv(args.data)

X = df.drop(columns="fraude")
y = df["fraude"]

# Decoupage identique au TP02
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

# Entrainement Random Forest
model = RandomForestClassifier(
    n_estimators=args.n_estimators,
    max_depth=args.max_depth,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluation
predictions = model.predict(X_test)

f1 = f1_score(y_test, predictions)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)

# Prediction pour Mme Benali
benali = pd.DataFrame([{
    "montant": 1800.0,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}])

proba_benali = float(model.predict_proba(benali)[0, 1])

# Options d'enregistrement MLflow
options = dict(
    input_example=X_test[:3],
    pyfunc_predict_fn="predict_proba",
    skops_trusted_types=["sklearn.tree._tree.Tree"]
)

# Suivi MLflow et sauvegarde
with mlflow.start_run():

    mlflow.log_params({
        "n_estimators": args.n_estimators,
        "max_depth": args.max_depth
    })

    mlflow.log_metrics({
        "f1": f1,
        "precision": precision,
        "recall": recall,
        "proba_benali": proba_benali
    })

    if args.sortie_modele:
        mlflow.sklearn.save_model(
            model,
            args.sortie_modele,
            **options
        )

    elif args.nom_registre:
        mlflow.sklearn.log_model(
            model,
            name="model",
            registered_model_name=args.nom_registre,
            **options
        )

    else:
        raise ValueError(
            "Preciser --sortie_modele ou --nom_registre"
        )

print(
    f"F1 = {f1:.4f} | "
    f"Precision = {precision:.4f} | "
    f"Recall = {recall:.4f} | "
    f"proba Mme Benali = {proba_benali:.4f}"
)
