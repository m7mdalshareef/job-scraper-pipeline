from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import csv

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://quotes.toscrape.com/js/")

wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.CLASS_NAME, "quote")))

with open("raw_data/quotes_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["quote", "author", "tags"])

    while True:
        quote_elements = driver.find_elements(By.CLASS_NAME, "quote")

        for quote in quote_elements:
            text = quote.find_element(By.CLASS_NAME, "text").text
            author = quote.find_element(By.CLASS_NAME, "author").text
            tags = [tag.text for tag in quote.find_elements(By.CLASS_NAME, "tag")]
            writer.writerow([text, author, ",".join(tags)])

        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "li.next > a")
            next_btn.click()
            wait.until(EC.staleness_of(quote_elements[0]))
        except NoSuchElementException:
            break

driver.quit()
