import random
import string

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import BUTTON_ENTRY, FIELD_IMAIL, FIELD_PASSWORD
from data import EMAIL_FOR_TESTS, PASSWORD_FOR_TESTS

from selenium.webdriver.common.by import By

def generate_login():

    random_digits = ''.join([str(random.randint(0, 9)) for _ in range(3)])
    login = f"Test{random_digits}@yandex.ru"

    return login

def generate_password():

    characters = string.ascii_letters + string.digits
    password = ''.join(random.choices(characters, k=6))
   
    return password

def wait_and_check_button_text(driver, locator, expected_text, timeout=3):

    assert WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator)).text == expected_text


def fill_login_form(driver):
    
    wait = WebDriverWait(driver, 5)
    
    field_email = wait.until(EC.element_to_be_clickable((By.XPATH, FIELD_IMAIL)))
    field_email.clear()
    field_email.send_keys(EMAIL_FOR_TESTS)

    field_password = wait.until(EC.element_to_be_clickable((By.XPATH, FIELD_PASSWORD)))
    field_password.clear()
    field_password.send_keys(PASSWORD_FOR_TESTS)

    driver.find_element(By.XPATH, BUTTON_ENTRY).click()

    
    

    