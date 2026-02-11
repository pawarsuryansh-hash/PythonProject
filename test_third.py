import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def driver():
    options = Options()
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    yield driver
    driver.quit()

@pytest.mark.smoke
def test_first():
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/")
    time.sleep(5)

    @pytest.mark.smoke
    def test_second():
        driver = webdriver.Chrome()
        driver.get("https://rahulshettyacademy.com/")
        time.sleep(5)