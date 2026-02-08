import pandas as pd
from pathlib import Path

df = pd.read_csv("raw_data/jobs_raw.csv")

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].str.strip()

df = df.drop_duplicates()
df = df.dropna(subset=["job_title", "company"])    
df['job_title'] = df['job_title'].str.lower()
df['company'] = df['company'].str.lower()
df = df.reset_index(drop=True)
Path("clean_data").mkdir(exist_ok=True)
df.to_csv("clean_data/jobs_clean.csv", index=False)