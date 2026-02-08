from flask import Flask, jsonify, request
import pandas as pd
import os

app = Flask(__name__)
CSV_FILE = "clean_data/jobs_clean.csv"

def get_df():
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE).fillna("")
    return pd.DataFrame(columns=["job_title", "company", "location"])
@app.route("/jobs", methods=["GET"])
def get_all_jobs():
    df = get_df()
    jobs_list = df.to_dict(orient="records")
    return jsonify({
        "total": len(jobs_list),
        "data": jobs_list
    })

@app.route("/jobs/<int:index>", methods=["GET"])
def get_job_by_id(index):
    df = get_df()
    if index < 0 or index >= len(df):
        return jsonify({"error": "Job not found"}), 404
    job = df.iloc[index].to_dict()
    return jsonify(job)


@app.route("/stats", methods=["GET"])
def get_stats():
    df = get_df()
    total_count = len(df)
    top_titles = df["job_title"].value_counts().head(5).to_dict()
    top_locations = df["location"].value_counts().head(5).to_dict()
    python_jobs = df[df["job_title"].str.contains("python", case=False, na=False)]
    python_count = len(python_jobs)
    non_python_count = total_count - python_count
    
    return jsonify({
        "total_jobs": total_count,
        "python_jobs": python_count,
        "other_jobs": non_python_count,
        "top_titles": top_titles,
        "top_locations": top_locations
    })


@app.route("/refresh", methods=["POST"])
def refresh_data():

    return jsonify({"status": "success", "message": "Refresh triggered (Logic pending)"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)