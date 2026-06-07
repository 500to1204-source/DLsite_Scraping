pip install selenium

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import csv
driver = webdriver.Chrome()
driver.get("https://www.dlsite.com/home/global-ranking/week?category=comic&locale=zh_JP")
html = driver.page_source
driver.quit()  # Close the driver after getting the source

# Parse the HTML with BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

# Find the ranking table
table = soup.find('table', id='ranking_table')

# List to hold the data
data = []

# Create DataFra# Extract each row
rows = table.find('tbody').find_all('tr')
for row in rows:
    # Get rank
    rank_div = row.find('div', class_='rank_no')
    if rank_div:
        rank = rank_div.text.strip()
    else:
        continue
    
    # Get comic name
    name_a = row.find('dt', class_='work_name').find('a')
    if name_a:
        name = name_a.text.strip()
    else:
        continue
    
    # Append to data list
    data.append({'Rank': rank, 'Comic Name': name})
    
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('top_100_comics.csv', index=False, encoding='utf-8-sig')

print("CSV file 'top_100_comics.csv' has been created with the top rankings.")