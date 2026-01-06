
from selenium.webdriver.support.ui import Select
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get('https://rahulshettyacademy.com/angularpractice/')

driver.find_element(By.NAME,"email").send_keys("hello@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID,"exampleCheck1").click()


#Xpath ==  //tagname[@attribute='value'] - //input[@type='submit']
#CSSselector == tagname[attribute='value']


driver.find_element(By.CSS_SELECTOR,"input[name='name']").send_keys('Smit Karanjia')

dropdown = Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dropdown.select_by_visible_text('Female')
dropdown.select_by_index(0)


driver.find_element(By.XPATH,"//input[@type='submit']").click()
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)

assert "Success" in message


driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys('Hello again')



driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()

time.sleep(2)