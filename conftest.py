import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture(scope="function")
def browserInstance(request):
    browser_name = request.config.getoption("browser_name")

    if browser_name == "chrome":
        service = ChromeService()
        driver = webdriver.Chrome(service=service)

    elif browser_name == "firefox":
        service = FirefoxService()
        driver = webdriver.Firefox(service=service)

    else:
        raise ValueError("Unsupported browser")

    driver.implicitly_wait(5)
    
    driver.maximize_window()
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver
    driver.close()
