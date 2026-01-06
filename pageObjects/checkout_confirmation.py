from selenium.webdriver.common.by import By
import time

class Checkout_Confirmation:
    def __init__(self,driver):
        self.driver = driver
        self.checkout_button = (By.XPATH,"//button[normalize-space()='Checkout']")
        self.country_input = (By.XPATH, "//input[@id='country']")
        self.country_option = (By.XPATH,"//div[@class='suggestions']/ul")
        self.checkbox = (By.XPATH,"//label[@for='checkbox2']")
        self.submit_button = (By.XPATH,"//input[@value='Purchase']")
        self.success_message = (By.XPATH,"//div[@class='alert alert-success alert-dismissible']")



    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()


    def enter_delivery_address(self,countryName):
        self.driver.find_element(*self.country_input).send_keys(countryName)
        time.sleep(5)
        countries = self.driver.find_elements(*self.country_option)
        print(len(countries))

        for country in countries:
            if country.text == countryName:
                country.click()
                break
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit_button).click()


    def validate_order(self):
        message = self.driver.find_element(*self.success_message).text
        print(message)
        assert "Success!" in message