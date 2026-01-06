from selenium.webdriver.common.by import By
from pageObjects.checkout_confirmation import Checkout_Confirmation

class ShopPage:
    def __init__(self,driver):
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR,"a[href*='shop']")
        self.product_cards = (By.XPATH,"//div[@class='card h-100']")
        self.checkout_button = (By.CSS_SELECTOR,".nav-link.btn.btn-primary")



    def add_product_to_cart(self,product_name1,product_name2):
        self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.product_cards)

        for product in products:
            productName = product.find_element(By.XPATH,"div/h4/a").text
            if productName == product_name1:
                product.find_element(By.XPATH,"div/button").click()
            elif productName == product_name2:
                product.find_element(By.XPATH,"div/button").click()

    def goToCart(self):
        self.driver.find_element(*self.checkout_button).click()
        confirmation = Checkout_Confirmation(self.driver)
        return confirmation