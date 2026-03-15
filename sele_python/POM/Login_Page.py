import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class Loginpaage():
    def __init__(self,driver):
        self.driver = driver


    def login(self,email,password):
        self.driver.find_element(By.XPATH, "//a[text()='Practice']").click()
        self.driver.find_element(By.XPATH, "//a[text()='Test Login Page']").click()
        self.driver.find_element(By.ID, "username").send_keys(email)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "submit").click()
        time.sleep(2)
        try:
            A = WebDriverWait(self.driver, 3).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.show"))
            )
            print(A.text)
            self.driver.close()
        except TimeoutException:
            pass
            print(self.driver.current_url)
            print(self.driver.find_element(By.XPATH, "//*[contains(text(),'successfully logged in')]").text)
            print(self.driver.find_element(By.XPATH, "//*[contains(text(),'Log out')]").text)





