"""Sert une version du modele du registre MLflow local."""

import sys
import mlflow.pyfunc
import pandas as pd
import uvicorn
from fastapi import FastAPI

VERSION, PORT = sys.argv[1], int(sys.argv[2])
modele = mlflow.pyfunc.load_model(f"models:/detection-fraude/{VERSION}")

app = FastAPI(title=f"detection-fraude v{VERSION}")

@app.get("/health")
def health():
    return {"statut": "ok", "version_modele": VERSION}

@app.post("/score")
def score(corps: dict):
    entree = corps["input_data"]
    X = pd.DataFrame(entree["data"], columns=entree["columns"])
    return modele.predict(X).tolist()

uvicorn.run(app, host="127.0.0.1", port=PORT)
