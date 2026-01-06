from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/angularpractice/shop")
driver.implicitly_wait(5)


products = driver.find_elements(By.XPATH,"//div[@class='card h-100']")
for product in products:
    productName = product.find_element(By.XPATH,"div/h4/a").text
    if productName == 'iphone X':
        product.find_element(By.XPATH,"div/button").click()
    elif productName == 'Blackberry':
        product.find_element(By.XPATH,"div/button").click()

time.sleep(3)

# # driver.find_elements(By.CSS_SELECTOR,"app-card:nth-child(1) div button").click()
# # driver.find_element(By.CSS_SELECTOR,"app-card:nth-child(3) div button").click()
driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").click()
driver.find_element(By.XPATH,"//button[normalize-space()='Checkout']").click()
driver.find_element(By.XPATH, "//input[@id='country']").send_keys("ind")
#time.sleep(5)
countries = driver.find_elements(By.XPATH,"//div[@class='suggestions']/ul")
print(len(countries))

for country in countries:
    if country.text == "India":
        country.click()
        break

driver.find_element(By.XPATH,"//label[@for='checkbox2']").click()
driver.find_element(By.XPATH,"//input[@value='Purchase']").click()
message = driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']").text

print(message)

assert "Success!" in message