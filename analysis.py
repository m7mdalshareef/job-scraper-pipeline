import numpy as np
import pandas as pd

df = pd.read_csv("clean_data/jobs_clean.csv")

total_jobs = len(df)
print(f"Total number of jobs: {total_jobs}\n")

print("Top 10 job titles:")
print(df['job_title'].value_counts().head(10),"\n")
print("Top 10 hiring companies:")
print(df['company'].value_counts().head(10))
print("Top 10 locations:")
print(df['location'].value_counts().head(10))
python_jobs_count = df['job_title'].str.contains('python', case=False).sum()
python_percentage = (python_jobs_count / total_jobs) * 100
print(f"Insight: Percentage of jobs mentioning 'python': {python_percentage:.2f}%")
print(f"({python_jobs_count} out of {total_jobs} jobs)")