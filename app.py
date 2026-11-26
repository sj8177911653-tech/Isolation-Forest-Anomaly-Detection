
import os
import pandas as pd
from flask import Flask, render_template, request, jsonify, send_from_directory
from sklearn.ensemble import IsolationForest

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

os.makedirs("data", exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sample")
def sample():
    return send_from_directory("data", "sample_anomalies.csv", as_attachment=True)

@app.route("/detect", methods=["POST"])
def detect():
    try:
        if "file" not in request.files:
            return jsonify({"error": "Please upload a CSV file."}), 400

        file = request.files["file"]

        if file.filename == "":
            return jsonify({"error": "No file selected."}), 400

        if not file.filename.lower().endswith(".csv"):
            return jsonify({"error": "Only CSV files are supported."}), 400

        contamination = float(request.form.get("contamination", 0.05))
        estimators = int(request.form.get("estimators", 100))

        if not 0.001 <= contamination <= 0.5:
            return jsonify({"error": "Contamination must be between 0.001 and 0.5."}), 400

        if not 10 <= estimators <= 500:
            return jsonify({"error": "Estimators must be between 10 and 500."}), 400

        df = pd.read_csv(file)

        numeric_df = df.select_dtypes(include="number").copy()
        numeric_df = numeric_df.replace([float("inf"), float("-inf")], float("nan"))
        numeric_df = numeric_df.dropna(axis=1, how="all")

        if numeric_df.shape[1] < 2:
            return jsonify({"error": "CSV must contain at least two numeric columns."}), 400

        if len(numeric_df) < 10:
            return jsonify({"error": "Please upload at least 10 valid numeric rows."}), 400

        numeric_df = numeric_df.fillna(numeric_df.median())

        model = IsolationForest(
            n_estimators=estimators,
            contamination=contamination,
            random_state=42
        )

        predictions = model.fit_predict(numeric_df)
        scores = -model.decision_function(numeric_df)

        x_feature = numeric_df.columns[0]
        y_feature = numeric_df.columns[1]

        results = pd.DataFrame({
            "x": numeric_df[x_feature],
            "y": numeric_df[y_feature],
            "label": predictions,
            "anomaly_score": scores
        })

        points = []
        for _, row in results.iterrows():
            points.append({
                "x": float(row["x"]),
                "y": float(row["y"]),
                "label": "Anomaly" if row["label"] == -1 else "Normal",
                "score": float(row["anomaly_score"])
            })

        anomaly_count = int((predictions == -1).sum())

        return jsonify({
            "success": True,
            "total_records": len(results),
            "anomalies": anomaly_count,
            "normal": len(results) - anomaly_count,
            "x_feature": x_feature,
            "y_feature": y_feature,
            "points": points
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 400

if __name__ == "__main__":
    app.run(debug=True)
