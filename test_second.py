import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()



def test_launch_Page(request):
    driver = webdriver.Chrome(request.param)
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")

@pytest.mark.smoke
def test_dropdown(driver):
    wait = WebDriverWait(driver, 10)
    driver.find_element(By.Name, "https://rahulshettyacademy.com/AutomationPractice/").click()
    time.sleep(5)

