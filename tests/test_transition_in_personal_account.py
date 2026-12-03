from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import LINK_ACCOUNT


def test_transition_in_personal_account(driver, autorisation_personal_acount):
    autorisation_personal_acount

    assert WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, LINK_ACCOUNT))).is_displayed()
