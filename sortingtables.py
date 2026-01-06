from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()

#click on column header
#collect all vege names in one list (browser sorted list)
#sort this vege list ==> new sorted list 
#vegelist and sorted list should be equal

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

driver.find_element(By.XPATH,"//span[.='Veg/fruit name']").click()
browser_sorted_list = driver.find_elements(By.CSS_SELECTOR,"table tr td:nth-child(1)")
sorted_list = []
for element in browser_sorted_list:
    sorted_list.append(element.text)
print(sorted_list)

sorted_by_selenium = sorted_list.copy()

sorted_list.sort()
print(sorted_list)

assert sorted_by_selenium == sorted_list

time.sleep(2)