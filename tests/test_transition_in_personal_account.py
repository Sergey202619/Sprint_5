from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC

from locators import LINK_ACCOUNT
from utils import wait_and_check_button_text

def test_transition_in_personal_account(driver, autorisation_personal_acount):
    autorisation_personal_acount

    wait_and_check_button_text(driver, (By.XPATH, LINK_ACCOUNT), 'Профиль', timeout=3)

