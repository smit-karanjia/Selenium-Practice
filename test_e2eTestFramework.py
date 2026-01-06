import json
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from pageObjects.login import LoginPage
from pageObjects.ShopPage import ShopPage
from pageObjects.checkout_confirmation import Checkout_Confirmation

test_data_path = "data/test_e2eTestFramework.json"


with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data['data']



@pytest.mark.parametrize("test_list_item", test_list)
def test_e2e(browserInstance,test_list_item):
    
    driver = browserInstance
    
    
    loginpage = LoginPage(driver)
    shoppage = loginpage.login(test_list_item["userEmail"], test_list_item["userPassword"])
    
    
    shoppage.add_product_to_cart(test_list_item["product1Name"], test_list_item["product2Name"])
    confirmation = shoppage.goToCart()
    confirmation.checkout()
    confirmation.enter_delivery_address("India")
    confirmation.validate_order()



    # time.sleep(3)

    # # # driver.find_elements(By.CSS_SELECTOR,"app-card:nth-child(1) div button").click()
    # # # driver.find_element(By.CSS_SELECTOR,"app-card:nth-child(3) div button").click()
    
    