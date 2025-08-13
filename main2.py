from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

# web_url = "https://orteil.dashnet.org/cookieclicker/"
web_url = "https://ozh.github.io/cookieclicker/"

service = Service(executable_path='chromedriver.exe')
driver = webdriver.Chrome(service=service)

driver.get(web_url)

eng_lang = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "langSelect-EN"))
)

eng_lang.click()

# Get the Store panel element (scrollable area)
store_element = WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.ID, "sectionRight"))
)

# Scroll the store to reveal all products
driver.execute_script(
    "arguments[0].scrollTop = arguments[0].scrollHeight", store_element
)

cookie_button = WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.ID, "bigCookie"))
)

while True:
    cookie_button.click()

    for i in range(4):
        upgrade_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, f"product{i}"))
        )

        if "disabled" not in upgrade_button.get_attribute("class"):
            upgrade_button.click()
            break
