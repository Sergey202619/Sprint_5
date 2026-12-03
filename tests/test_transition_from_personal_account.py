from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import LINK_ACCOUNT, BUTTON_CONSTRUKTOR, BUTTON_ORDER, LINK_LOGO
from utils import wait_and_check_button_text

class TestTransitionFromPersonalAccount:
    def test_transition_from_personal_account_button_construktor(self, driver, autorisation_personal_acount):
        
        autorisation_personal_acount
        wait_and_check_button_text(driver, (By.XPATH, LINK_ACCOUNT), 'Профиль', timeout=3)
        driver.find_element(By.XPATH, BUTTON_CONSTRUKTOR).click()

        assert WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, BUTTON_ORDER))).is_displayed()

    def test_transition_from_personal_account_logo(self, driver, autorisation_personal_acount):
                
        autorisation_personal_acount
        wait_and_check_button_text(driver, (By.XPATH, LINK_ACCOUNT), 'Профиль', timeout=3)
        driver.find_element(By.XPATH, LINK_LOGO).click()

        assert WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, BUTTON_ORDER))).is_displayed()
