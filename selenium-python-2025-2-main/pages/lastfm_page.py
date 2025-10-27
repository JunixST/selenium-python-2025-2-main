from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

class LastFMPage:
    URL = "https://www.last.fm"

    def __init__(self, context):
        self.driver = webdriver.Chrome()
        self.context = context

    def open(self):
        self.driver.get(self.URL)
        self.driver.maximize_window()

    def search_artist(self, artist_name):
        box = self.driver.find_element(By.NAME, "q")
        box.send_keys(artist_name)
        box.send_keys(Keys.RETURN)
        time.sleep(3)

    def open_first_result(self):
        first = self.driver.find_element(By.CSS_SELECTOR, "li.artist-result a")
        first.click()
        time.sleep(3)

    def has_last_release(self):
        try:
            self.driver.find_element(By.XPATH, "//section[contains(., 'Latest release') or contains(., 'Último lanzamiento')]")
            return True
        except:
            return False

    def close(self):
        self.driver.quit()
