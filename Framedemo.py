from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
driver = webdriver.Chrome()
driver.implicitly_wait(2)

driver.get("https://the-internet.herokuapp.com/iframe")

# Step 1: Switch into the iframe
driver.switch_to.frame("mce_0_ifr")

# Step 2: Locate the editor
editor = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "tinymce"))
)

# Step 3: Clear existing text (properly)
editor.send_keys(Keys.CONTROL + "a")
editor.send_keys(Keys.DELETE)

# Step 4: Type new text
editor.send_keys("I am able to automate frames.")

# # Step 5: Come back to main page
# driver.switch_to.default_content()

time.sleep(3)
driver.quit()
