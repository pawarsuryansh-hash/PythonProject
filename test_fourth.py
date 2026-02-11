import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture(scope="module")
def driver():
    options = webdriver.ChromeOptions()
    # options.add_argument("start-maximized")
    driver = webdriver.Chrome(options=options)
    driver.get("https://chatgpt.com/?utm_source=google&utm_medium=paid_search&utm_campaign=GOOG_C_SEM_GBR_Core_CHT_BAU_ACQ_PER_MIX_ALL_APAC_IN_EN_032525&c_id=22370388714&c_agid=177344203135&c_crid=741704613486&c_kwid={keywordid}&c_ims=&c_pms=9302986&c_nw=g&c_dvc=c&gad_source=1&gad_campaignid=22370388714&gbraid=0AAAAA-I0E5dZkxhs2y_MqZQiKuzysuWb4&gclid=Cj0KCQiA7fbLBhDJARIsAOAqhsfcriC88P1e1A08Z0xb0o3TrCo0sTzxJ1oaTyKlx-ccUbbpe3gyJSsaAgSXEALw_wcB")

    yield driver
    driver.quit()

def test_title(driver):
    driver.maximize_window()
    driver.implicitly_wait(10)
    input = driver.find_element(By.XPATH,"//p[@data-placeholder='Ask anything']")
    input.click()
    input.clear()
    input.send_keys("Python selenium")
    time.sleep(10)
    enterbtn =driver.find_element(By.XPATH,"//button[@id='composer-submit-button']")
    enterbtn.click()
    time.sleep(10)

