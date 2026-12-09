"""Prediksi risiko attrition karyawan Jaya Jaya Maju.

Contoh penggunaan:
    python prediction.py
    python prediction.py --input data_baru.csv --output hasil.csv
    python prediction.py --threshold 0.6

File input berformat sama dengan employee_data.csv
(kolom Attrition boleh tidak ada atau kosong).
"""
import argparse
import os

import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "attrition_model.joblib")
DEFAULT_INPUT = os.path.join(BASE_DIR, "data", "employee_data.csv")
DEFAULT_OUTPUT = os.path.join(BASE_DIR, "prediction_result.csv")

RISK_BINS = [-0.01, 0.3, 0.6, 1.0]
RISK_LABELS = ["Rendah", "Sedang", "Tinggi"]


def load_model(path=MODEL_PATH):
    """Memuat pipeline model yang sudah dilatih."""
    return joblib.load(path)


def predict(df, model, threshold=0.5):
    """Mengembalikan probabilitas, prediksi, dan tingkat risiko attrition."""
    features = list(model.feature_names_in_)
    missing = sorted(set(features) - set(df.columns))
    if missing:
        raise ValueError(f"Kolom tidak ada di data input: {missing}")

    if "EmployeeId" in df.columns:
        employee_id = df["EmployeeId"]
    else:
        employee_id = range(1, len(df) + 1)

    proba = model.predict_proba(df[features])[:, 1]
    result = pd.DataFrame({
        "EmployeeId": employee_id,
        "AttritionProbability": proba.round(4),
        "PredictedAttrition": (proba >= threshold).astype(int),
    })
    result["RiskLevel"] = pd.cut(proba, RISK_BINS, labels=RISK_LABELS)
    return result


def main():
    parser = argparse.ArgumentParser(
        description="Prediksi risiko attrition karyawan")
    parser.add_argument("--input", default=DEFAULT_INPUT)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument("--threshold", type=float, default=0.5)
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    result = predict(df, load_model(), args.threshold)
    result.to_csv(args.output, index=False)

    risk_counts = result["RiskLevel"].value_counts()
    top_risk = result.sort_values("AttritionProbability", ascending=False)

    print(f"Jumlah karyawan diprediksi : {len(result)}")
    print(f"Diprediksi akan keluar     : {result['PredictedAttrition'].sum()}")
    print("Distribusi tingkat risiko  :")
    print(risk_counts.reindex(RISK_LABELS[::-1]).to_string())
    print("\n10 karyawan dengan risiko tertinggi:")
    print(top_risk.head(10).to_string(index=False))
    print(f"\nHasil lengkap disimpan ke: {args.output}")


if __name__ == "__main__":
    main()
