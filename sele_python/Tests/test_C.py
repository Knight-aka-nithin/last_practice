
import json
import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
driver.implicitly_wait(4)

Q =driver.find_elements(By.XPATH, "//select[@id='animals']/option")
for q in Q:
    print(q.text.strip())


# options = driver.find_elements(By.XPATH, "//select[@id='animals']/option")
# animals_list = [opt.text.strip() for opt in options]
# print(animals_list)
