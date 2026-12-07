import pytest
from data import BASE_URL
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import FIELD_IMAIL, FIELD_PASSWORD, BUTTON_ENTRY, BUTTON_PERSONAL_CABINET
from utils import wait_and_check_button_text, fill_login_form

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.get(BASE_URL)
    yield browser
    browser.quit()



@pytest.fixture
def autorisation_personal_acount(driver):
    
    driver.find_element(By.XPATH, BUTTON_PERSONAL_CABINET).click()
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)
    
    fill_login_form(driver)
        
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_PERSONAL_CABINET), 'Личный Кабинет', timeout=3)
    driver.find_element(By.XPATH, BUTTON_PERSONAL_CABINET).click()
    return driver

