from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC

from locators import LINK_ACCOUNT, BUTTON_CONSTRUKTOR, BUTTON_ORDER, LINK_LOGO
from utils import wait_and_check_button_text

def test_transition_from_personal_account_button_construktor(driver, autorisation_personal_acount):
   
    autorisation_personal_acount
    wait_and_check_button_text(driver, (By.XPATH, LINK_ACCOUNT), 'Профиль', timeout=3)
    driver.find_element(By.XPATH, BUTTON_CONSTRUKTOR).click()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ORDER), 'Оформить заказ', timeout=3)

def test_transition_from_personal_account_logo(driver, autorisation_personal_acount):
        
    autorisation_personal_acount
    wait_and_check_button_text(driver, (By.XPATH, LINK_ACCOUNT), 'Профиль', timeout=3)
    driver.find_element(By.XPATH, LINK_LOGO).click()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ORDER), 'Оформить заказ', timeout=3)

