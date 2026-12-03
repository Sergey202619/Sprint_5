from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from locators import INPUT_NAME, INPUT_LOGIN, INPUT_PASSWORD, BUTTON_REGISTRATION, BUTTON_LOGIN_ACCOUNT, LINK_TO_REGISTR, INCORRECT_PASSWORD 
from utils import generate_login, generate_password, wait_and_check_button_text
from data import LOGIN_URL

class TestVerificationLogin:
    def test_verification_of_successful_registration(self, driver):
        driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()
        wait_and_check_button_text(driver, (By.XPATH, LINK_TO_REGISTR), 'Зарегистрироваться', timeout=3)
        driver.find_element(By.XPATH, LINK_TO_REGISTR).click()
        
        wait_and_check_button_text(driver, (By.XPATH, BUTTON_REGISTRATION), 'Зарегистрироваться', timeout=3)
        driver.find_element(By.XPATH, INPUT_NAME).send_keys('Goga')
        driver.find_element(By.XPATH, INPUT_LOGIN).send_keys(generate_login())
        driver.find_element(By.XPATH, INPUT_PASSWORD).send_keys(generate_password())

        driver.find_element(By.XPATH, BUTTON_REGISTRATION).click()

        WebDriverWait(driver, 5).until(EC.url_to_be((LOGIN_URL)))

        assert driver.current_url == LOGIN_URL

    def test_login_with_incorrect_password(self, driver):
        driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()
        wait_and_check_button_text(driver, (By.XPATH, LINK_TO_REGISTR), 'Зарегистрироваться', timeout=3)
        driver.find_element(By.XPATH, LINK_TO_REGISTR).click()

        wait_and_check_button_text(driver, (By.XPATH, BUTTON_REGISTRATION), 'Зарегистрироваться', timeout=3)
        driver.find_element(By.XPATH, INPUT_NAME).send_keys('Goga')
        driver.find_element(By.XPATH, INPUT_LOGIN).send_keys(generate_login())
        driver.find_element(By.XPATH, INPUT_PASSWORD).send_keys('12345')
        driver.find_element(By.XPATH, BUTTON_REGISTRATION).click()

        assert driver.find_element(By.XPATH, INCORRECT_PASSWORD).text == 'Некорректный пароль'

