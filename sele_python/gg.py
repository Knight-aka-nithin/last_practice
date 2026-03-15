import time
from operator import index
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
driver.implicitly_wait(4)
wait=WebDriverWait(driver,10)


# headers = driver.find_elements(By.CSS_SELECTOR, "#productTable thead tr th")
# header_maps = {header.text.strip() :index
#     for index, header in enumerate(headers)
#     }
# rows=[]
#
# rows=driver.find_elements(By.XPATH, "//table[@id='productTable']/tbody/tr")
# element = driver.find_element(By.XPATH, "//tr/td/input[@type='checkbox']")
# driver.execute_script("arguments[0].scrollIntoView();", element)
# time.sleep(3)
# gadgets=["Tablet","Smart","Earbuds","Tele","Action","Speaker","Mouse 20","Gaming","Router","Fitness","Tracker","Headset","Reader"]
#
# # product_to_find = "Wireless Earbuds"
#
# pages = driver.find_elements(By.CSS_SELECTOR, "#pagination li a")
# total_pages = len(pages)
#
# for page_number in range(1, total_pages + 1):
#
#     driver.find_element(
#         By.XPATH,
#         f"//ul[@id='pagination']//a[text()='{page_number}']"
#                         ).click()
#
#     wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table tbody tr")))
#
#     rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
#
#     for row in rows:
#         for g in gadgets:
#              if g in row.text:
#                  row.find_element(By.XPATH, ".//input[@type='checkbox']").click()
#                  break
#
# driver.find_element(By.CSS_SELECTOR,"#Wikipedia1_wikipedia-search-input").send_keys("Taste")
# driver.find_element(By.CSS_SELECTOR,".wikipedia-search-button").click()
# search_items=driver.find_elements(By.CSS_SELECTOR,".wikipedia-search-results div a")
# # print(search_items)
# P=driver.current_window_handle
# # L= driver.window_handles
# for item in search_items:
#     # print(item.text)
#     if item.text == "Taste":
#         item.click()
#         time.sleep(5)
# L= driver.window_handles
# print(f"driver.window_handles:",len(L))
# driver.switch_to.window(L[1])
# driver.close()
#
# driver.switch_to.window(L[0])

# for i in range(2):
#     driver.find_element(By.CSS_SELECTOR,"button[onclick='toggleButton(this)']").click()
#     # time.sleep(5)
#
#
# driver.find_element(By.ID,"alertBtn").click()
# time.sleep(2)
# alert=driver.switch_to.alert
# alert.accept()
#
#
# driver.find_element(By.ID,"confirmBtn").click()
# time.sleep(2)
# alert.dismiss()
# x="nithin"
# driver.find_element(By.ID,"promptBtn").click()
# time.sleep(2)
# alert.send_keys(x)
# alert.accept()
# y=driver.find_element(By.ID,"demo").text
# if x in y:
#     print(y)

#
# driver.find_element(By.CSS_SELECTOR,"#PopUp").click()
# L= driver.window_handles
# print(f"driver.window_handles:",len(L))
# time.sleep(1)
# driver.switch_to.window(L[1])
# print("Title:", driver.title)
# print("URL:", driver.current_url)
# driver.maximize_window()
# driver.find_element(By.CSS_SELECTOR,"#navbarDropdown").click()
# time.sleep(6)
# driver.close()
#
# driver.switch_to.window(L[0])
# time.sleep(2)

#
# element = driver.find_element(By.CSS_SELECTOR, "button.dropbtn")
# driver.execute_script("arguments[0].scrollIntoView();", element)
# action=ActionChains(driver)
# action.move_to_element(driver.find_element(By.CSS_SELECTOR,"button.dropbtn")).perform()
# # time.sleep(6)
# driver.find_element(By.XPATH,"//a[contains(text(),'Mobiles')]").click()
# # time.sleep(3)
#
# one= driver.find_element(By.CSS_SELECTOR,"#field1").get_attribute("value")
# action.double_click(driver.find_element(By.XPATH,"//button[contains(text(),'Copy Text')]")).perform()
# two= driver.find_element(By.CSS_SELECTOR,"#field2").get_attribute("value")
# assert one == two
# source=driver.find_element(By.CSS_SELECTOR,"div#draggable")
# target=driver.find_element(By.CSS_SELECTOR,"div#droppable")
#
# action.drag_and_drop(source,target).perform()
# time.sleep(3)
#
# slider = driver.find_element(By.XPATH, "(//*[@class='ui-slider-handle ui-corner-all ui-state-default'])[1]")
#
# action.click_and_hold(slider).move_by_offset(50, 0).release().perform()
# time.sleep(7)


shadow_host1= driver.find_element(By.CSS_SELECTOR,"#shadow_host")
shadow_root1= shadow_host1.shadow_root
shadow_host2=shadow_root1.find_element(By.CSS_SELECTOR,"#nested_shadow_host")
shadow_root2= shadow_host2.shadow_root

box=shadow_root1.find_element(By.CSS_SELECTOR,"input[type=text]")
box.send_keys("hello,shadow dom has been penetrated.")

shadow_root1.find_element(By.CSS_SELECTOR,"input[type=checkbox]").click()
time.sleep(1)
shadow_root1.find_element(By.CSS_SELECTOR,"input[type=text]")
time.sleep(1)
driver.find_element(By.XPATH,"//a[contains(text(),'Youtube')]").click()
time.sleep(7)











































# W=[]
# Q =driver.find_elements(By.XPATH, "//select[@id='animals']/option")
# for q in Q:
#     W.append(q.text.strip())
#      print(W)
# ['Cat', 'Cheetah', 'Deer', 'Dog', 'Elephant', 'Fox', 'Giraffe', 'Lion', 'Rabbit', 'Zebra']
# options = driver.find_elements(By.XPATH, "//select[@id='animals']/option")
# animals_list = [opt.text.strip() for opt in options]
# print(animals_list)



