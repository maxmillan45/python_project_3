from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.jumia.co.ke/flash-sales/")

time.sleep(6)  # let page fully load

# Get product cards (more stable selector)
products = driver.find_elements(By.CSS_SELECTOR, "article.prd._fb.col.c-prd")

data = []

for p in products:
    try:
        name = p.find_element(By.CSS_SELECTOR, "h3.name").text
    except:
        name = ""

    try:
        new_price = p.find_element(By.CSS_SELECTOR, "div.prc").text
    except:
        new_price = ""

    try:
        old_price = p.find_element(By.CSS_SELECTOR, "div.old").text
    except:
        old_price = ""

    try:
        discount = p.find_element(By.CSS_SELECTOR, "div.tag._dsct").text
    except:
        discount = ""

    data.append({
        "Product Name": name,
        "New Price": new_price,
        "Old Price": old_price,
        "% Discount": discount
    })

driver.quit()

df = pd.DataFrame(data)
df.to_csv("flash_sales.csv", index=False)

print("Saved to flash_sales.csv")