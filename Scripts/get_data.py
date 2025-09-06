from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

import time
import sys

links = ['https://www.apollopharmacy.in/', 'https://pharmeasy.in/', 'https://www.netmeds.com/', 'https://www.1mg.com/', 'https://www.practo.com/']

url = links[0]
# keyword = 'diabetes'  search-medicines/diabetes
url = url + 'search-medicines/diabetes'
driver.get(url)

## step 1: get elements and store it offline , data folder
## step 2: extract whats needed store in list of dict (easy to convert to csv, json)
## step 3: convert to list of list and input it to the google sheets
# step 4: repeat for other weibsites also..


# element = '//div[@class="G"]' 
# title = '//div[@class="O"]/div/h2[1]'  .text
# amount = '//div[@class="O"]/div/h2[2]' .text
# price = '//div/p[text()[contains(., "₹")]]' .text

# elemns = driver.find_elements(By.XPATH, '//div[@class="G"]')

'''
# dynamic wait.. wait for all elements or max 20 secs
elemns = WebDriverWait(driver, 90).until(
     EC.presence_of_all_elements_located((By.XPATH, '//div[@class="G"]'))
)

for i, e in enumerate(elemns):
     html = e.get_attribute('innerHTML')
     with open(f'data/item{i+1}.html', 'w', encoding='utf-8') as file:
          file.write(html)

# driver.quit()  # Commented out to keep the browser open for manual inspection
'''

collected = set()
i = 1
try:
    while True:
        try:
            elemns = driver.find_elements(By.XPATH, '//div[@class="G"]')  # re-find elements each loop
            for e in elemns:
                try:
                    html = e.get_attribute('innerHTML')  # interact immediately
                    if html not in collected:
                        collected.add(html)
                        with open(f'data/item{i}.html', 'w', encoding='utf-8') as file:
                            file.write(html)
                        i += 1
                except Exception:
                    continue  # skip stale elements
        except Exception:
            continue  # skip errors in finding elements
        time.sleep(5)
except KeyboardInterrupt:
    print("Stopped collecting by user.")
    # Optionally: driver.quit()