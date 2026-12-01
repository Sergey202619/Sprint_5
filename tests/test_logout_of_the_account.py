from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC

from locators import BUTTON_EXIT, ENTRY_TITLE
from utils import wait_and_check_button_text

def test_logout_of_acount_button_exit(driver, autorisation_personal_acount):
    autorisation_personal_acount
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_EXIT), 'Выход', timeout=3)
    driver.find_element(By.XPATH, BUTTON_EXIT).click()
    wait_and_check_button_text(driver, (By.XPATH, ENTRY_TITLE), 'Вход', timeout=3)