import email
import json
import time
import pytest
from selenium.webdriver.support.select import Select
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC


days=['monday','wednesday','thursday']
data_path="D:/PythonProjects/PythonProject/last_practice/Test_data/B_data.json"

with open(data_path) as f:
    test_data=json.load(f)
    test_lists=test_data["data"]

@pytest.mark.parametrize("dat", test_lists)
def test_new_login(dat):
    driver = webdriver.Chrome()
    driver.get("https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    driver.implicitly_wait(4)
    wait = WebDriverWait(driver, 10)
    driver.find_element(By.ID,"name").send_keys(dat["name"])
    driver.find_element(By.ID,"email").send_keys(dat["email"])
    driver.find_element(By.ID,"phone").send_keys(dat["phone"])
    driver.find_element(By.ID,"textarea").send_keys(dat["address"])
    driver.find_element(By.ID,f"{dat["gender"]}").click()

    for day in days:
        driver.find_element(By.ID,day).click()
        time.sleep(1)

    driver.find_element(By.ID,"country").send_keys(dat["country"])
    driver.find_element(By.XPATH,"//select[@id='colors']").send_keys(dat["color"])
    Q =driver.find_elements(By.XPATH,"//select[@id='animals']/option")
    W = [q.text.strip() for q in Q]
    print(W)

    driver.find_element(By.XPATH,"//input[@id='datepicker']").send_keys(dat["mmddyy"])
    driver.find_element(By.XPATH,"//label[@for='animals']").click()
    driver.find_element(By.XPATH,"//input[@id='txtDate']").click()
    time.sleep(1)
    v= Select(driver.find_element(By.CSS_SELECTOR,"select.ui-datepicker-month"))
    v.select_by_visible_text('May')
    n = Select(driver.find_element(By.CSS_SELECTOR, "select.ui-datepicker-year"))
    n.select_by_visible_text('2020')
    driver.find_element(By.XPATH, "//*[@data-date = '30']").click()
    driver.find_element(By.ID,"start-date").send_keys("12032020")
    driver.find_element(By.ID,"end-date").send_keys("12032025")
    driver.find_element(By.CSS_SELECTOR,"button.submit-btn").click()
    a=driver.find_element(By.ID,"result").text
    print(a)
    file_input1 = driver.find_element(By.ID, "singleFileInput")

    file_input1.send_keys(r"C:\Users\Kalyan\Downloads\123.txt")
    driver.find_element(By.XPATH,"//button[contains(text(),'Single File')]").click()
    print(driver.find_element(By.CSS_SELECTOR,"#singleFileStatus").text)
    files = [
        r"C:\Users\Kalyan\Downloads\123.txt",
        r"C:\Users\Kalyan\Downloads\456.txt"
    ]
    file_input=driver.find_element(By.CSS_SELECTOR,"#multipleFilesInput")
    file_input.send_keys("\n".join(files))
    driver.find_element(By.XPATH, "//button[contains(text(),'Multiple File')]").click()
    print(driver.find_element(By.CSS_SELECTOR, "#multipleFilesStatus").text)
    # Get headers
    headers = driver.find_elements(By.XPATH, "//table[@name='BookTable']//th")

    header_map = {}
    for index, header in enumerate(headers):
        header_map[header.text.strip()] = index

    # Get rows
    rows = driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr[position()>1]")

    for row in rows:
        cols = row.find_elements(By.TAG_NAME, "td")

        if cols[header_map["Author"]].text == "Animesh":
            print(f"""
    Book Name : {cols[header_map["BookName"]].text}
    Author    : {cols[header_map["Author"]].text}
    Language  : {cols[header_map["Subject"]].text}
    Price     : {cols[header_map["Price"]].text}
    """)
            break


    #DYNAMIC TABLE
    headers = driver.find_elements(By.XPATH, "//tr[@id='headers']/th")

    header_map = {header.text.strip() :index
    for index, header in enumerate(headers)

    }


    rows = driver.find_elements(By.CSS_SELECTOR, "#rows tr")
    for row in rows:
        cols = row.find_elements(By.TAG_NAME, "td")
        names = cols[header_map["Name"]].text
        for n in names:
            if cols[header_map["Name"]].text == "Chrome":
                print("CPU load of Chrome process:" + cols[header_map["CPU (%)"]].text)
                print("Network speed of Chrome process:" + cols[header_map["Network (Mbps)"]].text)

            if cols[header_map["Name"]].text == "Firefox":
                print(f"Memory Size of Firefox process: {cols[header_map["Memory (MB)"]].text}")
                print(f"Disk space of Firefox process: {cols[header_map["Disk (MB/s)"]].text}")

            break

    time.sleep(2)

    element = driver.find_element(By.XPATH, "//tr/td/input[@type='checkbox']")
    driver.execute_script("arguments[0].scrollIntoView();", element)
    time.sleep(3)
    gadgets=["Tablet","Smart","Earbuds","Tele","Action","Speaker","Mouse 20","Gaming","Router","Fitness","Tracker","Headset","Reader"]
    pages = driver.find_elements(By.CSS_SELECTOR, "#pagination li a")
    total_pages = len(pages)

    for page_number in range(1, total_pages + 1):

        driver.find_element(
            By.XPATH,
            f"//ul[@id='pagination']//a[text()='{page_number}']"
                            ).click()

        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table tbody tr")))

        rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")

        for row in rows:
            for g in gadgets:
                 if g in row.text:
                     row.find_element(By.XPATH, ".//input[@type='checkbox']").click()
                     break

    driver.find_element(By.CSS_SELECTOR,"#Wikipedia1_wikipedia-search-input").send_keys("Taste")
    driver.find_element(By.CSS_SELECTOR,".wikipedia-search-button").click()
    search_items=driver.find_elements(By.CSS_SELECTOR,".wikipedia-search-results div a")
    for item in search_items:
        # print(item.text)
        if item.text == "Taste":
            item.click()
            time.sleep(5)
    L= driver.window_handles
    print(f"driver.window_handles:",len(L))
    driver.switch_to.window(L[1])
    driver.close()

    driver.switch_to.window(L[0])

    for i in range(2):
        driver.find_element(By.CSS_SELECTOR,"button[onclick='toggleButton(this)']").click()


    driver.find_element(By.ID,"alertBtn").click()
    time.sleep(2)
    alert=driver.switch_to.alert
    alert.accept()


    driver.find_element(By.ID,"confirmBtn").click()
    time.sleep(2)
    alert.dismiss()
    x="nithin"
    driver.find_element(By.ID,"promptBtn").click()
    time.sleep(2)
    alert.send_keys(x)
    alert.accept()
    y=driver.find_element(By.ID,"demo").text
    if x in y:
        print(y)


    driver.find_element(By.CSS_SELECTOR,"#PopUp").click()
    L= driver.window_handles
    print(f"driver.window_handles:",len(L))
    time.sleep(1)
    driver.switch_to.window(L[1])
    print("Title:", driver.title)
    print("URL:", driver.current_url)
    driver.maximize_window()
    driver.find_element(By.CSS_SELECTOR,"#navbarDropdown").click()
    time.sleep(6)
    driver.close()

    driver.switch_to.window(L[0])
    time.sleep(2)


    element = driver.find_element(By.CSS_SELECTOR, "button.dropbtn")
    driver.execute_script("arguments[0].scrollIntoView();", element)
    action=ActionChains(driver)
    action.move_to_element(driver.find_element(By.CSS_SELECTOR,"button.dropbtn")).perform()
    driver.find_element(By.XPATH,"//a[contains(text(),'Mobiles')]").click()

    one= driver.find_element(By.CSS_SELECTOR,"#field1").get_attribute("value")
    action.double_click(driver.find_element(By.XPATH,"//button[contains(text(),'Copy Text')]")).perform()
    two= driver.find_element(By.CSS_SELECTOR,"#field2").get_attribute("value")
    assert one == two
    source=driver.find_element(By.CSS_SELECTOR,"div#draggable")
    target=driver.find_element(By.CSS_SELECTOR,"div#droppable")

    action.drag_and_drop(source,target).perform()
    time.sleep(3)

    slider = driver.find_element(By.XPATH, "(//*[@class='ui-slider-handle ui-corner-all ui-state-default'])[1]")

    action.click_and_hold(slider).move_by_offset(50, 0).release().perform()
    time.sleep(7)

    shadow_host1 = driver.find_element(By.CSS_SELECTOR, "#shadow_host")
    shadow_root1 = shadow_host1.shadow_root
    shadow_host2 = shadow_root1.find_element(By.CSS_SELECTOR, "#nested_shadow_host")
    shadow_root2 = shadow_host2.shadow_root

    box = shadow_root1.find_element(By.CSS_SELECTOR, "input[type=text]")
    box.send_keys("hello,shadow dom has been penetrated.")

    shadow_root1.find_element(By.CSS_SELECTOR, "input[type=checkbox]").click()
    time.sleep(1)
    shadow_root1.find_element(By.CSS_SELECTOR, "input[type=text]")
    time.sleep(1)
    driver.find_element(By.XPATH, "//a[contains(text(),'Youtube')]").click()
    time.sleep(7)



