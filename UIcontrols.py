from selenium.webdriver.support.ui import Select
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/AutomationPractice/")



radiobutton = driver.find_elements(By.XPATH,"//input[@type='radio']")
print(len(radiobutton))

for button in radiobutton:
    if button.get_attribute("value") == "radio2":
        button.click()
        assert button.is_selected()
        break



assert driver.find_element(By.ID,"displayed-text").is_displayed()
driver.find_element(By.ID,"hide-textbox").click()
assert not driver.find_element(By.ID,"displayed-text").is_displayed()






time.sleep(2)