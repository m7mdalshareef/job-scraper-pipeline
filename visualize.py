import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

df = pd.read_csv("clean_data/jobs_clean.csv")

plots_dir = Path("plots")
plots_dir.mkdir(exist_ok=True)

top_jobs = df['job_title'].value_counts().head(10)

plt.figure(figsize=(10, 6))
plt.bar(top_jobs.index, top_jobs.values)
plt.title('Top 10 Job Titles')
plt.xlabel('Job Title')
plt.ylabel('Count')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("plots/top_job_titles.png")
plt.close()


top_locations = df['location'].value_counts().head(10)

plt.figure(figsize=(10, 6))
plt.bar(top_locations.index, top_locations.values)
plt.title('Top 10 Job Locations')
plt.xlabel('Location')
plt.ylabel('Count')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("plots/top_locations.png")
plt.close()

python_count = df['job_title'].str.contains('python', case=False).sum()
non_python_count = len(df) - python_count

plt.figure(figsize=(6, 6))
plt.bar(['Python Jobs', 'Non-Python Jobs'], [python_count, non_python_count])
plt.title('Python vs Non-Python Jobs')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig("plots/python_vs_non_python.png")
plt.close()
