from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os

driver_path = os.path.join(os.getcwd(), "chromedriver.exe")
service = Service(driver_path)

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.google.com")

print("✅ Chrome launched successfully!")
input("Press Enter to close...")
driver.quit()
