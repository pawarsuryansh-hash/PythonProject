import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.support.select import Select
# -------------------------
# Pytest Fixture (Setup & Teardown)
# -------------------------

# @pytest.fixture
# def driver():
#     options = Options()
#     options.add_argument("--start-maximized")
#
#     driver = webdriver.Chrome(options=options)
#     yield driver 
#     driver.quit()
@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    yield driver
    driver.quit()

# -------------------------
# Test Cases
# -------------------------

def test_launch_Practice_Page(driver):
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    time.sleep(5)
    assert driver.title == "Practice Page"
    checkbox = driver.find_element(By.ID, "checkBoxOption1").click()
    time.sleep(2)

@pytest.mark.smoke
def test_handel_dropdown(driver):
    dropdown = driver.find_element(By.ID, "dropdown-class-example")

    # Use Select to choose the option
    select = Select(dropdown)
    # select.select_by_visible_text("Option2")  # Can also use select_by_value("option2") or select_by_index(2)
    # select.select_by_visible_text("Option3")
    select.select_by_index(1)
    time.sleep(2)  # just to see it selected
    driver.quit()





