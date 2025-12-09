import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class InstaBot:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.driver = webdriver.Chrome(service=Service("chromedriver.exe"))

    def login(self):
        driver = self.driver
        driver.get("https://www.instagram.com/")
        driver.maximize_window()

        try:
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
        except TimeoutException:
            print("❌ Login page not loaded in time.")
            return

        # Enter login credentials
        driver.find_element(By.NAME, "username").send_keys(self.username)
        driver.find_element(By.NAME, "password").send_keys(self.password)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        # Handle save-login popups
        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Not Now')]"))
            ).click()
        except:
            pass

        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Not Now')]"))
            ).click()
        except:
            pass

        print("✅ Logged in successfully!")

    def _get_names(self):
        driver = self.driver
        time.sleep(2)
        scroll_box = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[@class='_aano']"))
        )

        last_ht, ht = 0, 1
        while last_ht != ht:
            last_ht = ht
            time.sleep(1)
            ht = driver.execute_script("""
                arguments[0].scrollTo(0, arguments[0].scrollHeight); 
                return arguments[0].scrollHeight;
            """, scroll_box)

        links = scroll_box.find_elements(By.TAG_NAME, 'a')
        names = [name.text for name in links if name.text != '']
        driver.find_element(By.XPATH, "//div[@role='dialog']//button").click()
        return names

    def get_unfollowers(self):
        driver = self.driver
        driver.get(f"https://www.instagram.com/{self.username}/")

        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'/following')]"))
        )

        # Following list
        driver.find_element(By.XPATH, "//a[contains(@href,'/following')]").click()
        time.sleep(2)
        following = self._get_names()

        # Followers list
        driver.find_element(By.XPATH, "//a[contains(@href,'/followers')]").click()
        time.sleep(2)
        followers = self._get_names()

        # Compare
        not_following_back = [user for user in following if user not in followers]

        if not not_following_back:
            print("🎉 Everyone follows you back! No unfollowers found.")
        else:
            print("⚠️ People who don’t follow you back:")
            for u in not_following_back:
                print(" -", u)

        return not_following_back


import getpass

def main():
    username = input("Enter your Instagram username: ")
    password = getpass.getpass("Enter your Instagram password: ")  # 🔒 hidden input

    bot = InstaBot(username, password)
    bot.login()
    unfollowers = bot.get_unfollowers()



if __name__ == "__main__":
    main()
