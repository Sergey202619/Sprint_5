import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import FIELD_IMAIL, FIELD_PASSWORD, BUTTON_ENTRY, BUTTON_PERSONAL_CABINET
from utils import wait_and_check_button_text

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.get("https://stellarburgers.education-services.ru/")
    yield browser
    browser.quit()

@pytest.fixture
def fill_login_form(driver):
    def _fill(email="Sergey_Yamkin_59_555@yandex.ru", password="111222"):
        wait = WebDriverWait(driver, 5)
        
        field_email = wait.until(EC.element_to_be_clickable((By.XPATH, FIELD_IMAIL)))
        field_email.clear()
        field_email.send_keys(email)

        field_password = wait.until(EC.element_to_be_clickable((By.XPATH, FIELD_PASSWORD)))
        field_password.clear()
        field_password.send_keys(password)

        driver.find_element(By.XPATH, BUTTON_ENTRY).click()

    return _fill

@pytest.fixture
def autorisation_personal_acount(driver, fill_login_form):
    
    driver.find_element(By.XPATH, BUTTON_PERSONAL_CABINET).click()
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)
    
    fill_login_form()
        
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_PERSONAL_CABINET), 'Личный Кабинет', timeout=3)
    driver.find_element(By.XPATH, BUTTON_PERSONAL_CABINET).click()
    return driver

