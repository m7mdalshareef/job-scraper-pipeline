# Job Scraper Pipeline


End-to-end Python project that:
- Scrapes job postings (static & dynamic)
- Cleans raw datasets
- Analyzes job market trends
- Visualizes insights
- Exposes data through a simple API

## Project Structure
raw_data/  raw scraped data
clean_data/  cleaned datasets
plots/  generated charts

scraper_static.py
scraper_dynamic.py
run_scrapers.py
clean_jobs.py
analysis.py
visualize.py
api.py


## Tech Stack
- Python
- Requests & BeautifulSoup
- Pandas
- Matplotlib
- Flask

## How to Run
```bash
pip install -r requirements.txt
python run_scrapers.py
python clean_jobs.py
python analysis.py
python visualize.py
python api.py
