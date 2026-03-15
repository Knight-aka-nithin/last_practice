import json
import pytest
from selenium import webdriver
from sele_python.POM.Login_Page import Loginpaage

test_data_path= "D:/PythonProjects/PythonProject/last_practice/Test_data/credentials.json"
# test_data_path = r"D:\PythonProjects\PythonProject\last_practice\sele_python\Test_data\credentials.json"

with open(test_data_path) as json_data:
    a = json.load(json_data)
    test_list= a["users"]
@pytest.mark.parametrize("user", test_list)
def test_e2cc(user):
    driver = webdriver.Chrome()
    driver.get("https://practicetestautomation.com/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    login = Loginpaage(driver)
    login.login(user["email"], user["password"])
