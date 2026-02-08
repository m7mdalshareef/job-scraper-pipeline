import requests
from bs4 import BeautifulSoup 
import csv

f = open("raw_data/jobs_raw.csv" , "w" , newline="" , encoding="utf-8")
writer = csv.writer(f)
writer.writerow(["job_title" , "company","location"])
url = "https://realpython.github.io/fake-jobs/"
response = requests.get(url)

soup = BeautifulSoup(response.text , "html.parser")
data = soup.select(".card")
for item in data : 
   title = item.select_one(".title").text.strip()
   company = item.select_one(".company").text.strip()
   location = item.select_one(".location").text.strip()
   writer.writerow([title , company , location])

f.close()


