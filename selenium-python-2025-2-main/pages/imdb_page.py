from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

class IMDbPage:
    URL = "https://www.imdb.com"

    def __init__(self, context):
        self.driver = webdriver.Chrome()
        self.context = context

    def open(self):
        self.driver.get(self.URL)
        self.driver.maximize_window()

    def search_movie(self, movie_name):
        box = self.driver.find_element(By.ID, "suggestion-search")
        box.send_keys(movie_name)
        box.send_keys(Keys.RETURN)
        time.sleep(3)

    def open_first_result(self):
        first = self.driver.find_element(By.CSS_SELECTOR, ".findResult a")
        first.click()
        time.sleep(3)

    def get_title_and_rating(self):
        title = self.driver.find_element(By.TAG_NAME, "h1").text
        rating = self.driver.find_element(By.CSS_SELECTOR, "span.sc-bde20123-1").text
        return title, rating

    def close(self):
        self.driver.quit()
