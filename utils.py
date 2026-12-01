import random
import string
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import BUTTON_PERSONAL_CABINET, BUTTON_ENTRY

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

    button = WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
    assert button.text == expected_text

def check_tab_current(driver, expected_text):
    time.sleep(1)
    tab_current = driver.find_element(By.XPATH, "//div[contains(@class,'tab_tab_type_current')]")
    assert tab_current.text == expected_text
    
    
    

    