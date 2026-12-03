from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import TAB_BUNS, TAB_SAUCES, TAB_FILLINGS, ACTIVE_TAB_SAUCES, ACTIVE_TAB_BUNS, ACTIVE_TAB_FILLINGS
from utils import wait_and_check_button_text

class TestConstruction:
    def test_of_transitions_tab_sauces(self, driver):
        wait_and_check_button_text(driver, (By.XPATH, TAB_SAUCES), 'Соусы', timeout=3)
        driver.find_element(By.XPATH, TAB_SAUCES).click()
        tab_current = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, ACTIVE_TAB_SAUCES)))

        assert tab_current.text == 'Соусы'

    def test_of_transitions_tab_fillings(self, driver):
        wait_and_check_button_text(driver, (By.XPATH, TAB_FILLINGS), 'Начинки', timeout=3)
        driver.find_element(By.XPATH, TAB_FILLINGS).click()  
        tab_current = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, ACTIVE_TAB_FILLINGS)))

        assert tab_current.text == 'Начинки'

    def test_of_transitions_tab_buns(self, driver):
        wait_and_check_button_text(driver, (By.XPATH, TAB_BUNS), 'Булки', timeout=3)

        driver.find_element(By.XPATH, TAB_SAUCES).click()
        tab_current = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, ACTIVE_TAB_SAUCES)))
        
        driver.find_element(By.XPATH, TAB_BUNS).click()  
        tab_current = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, ACTIVE_TAB_BUNS)))
        
        assert tab_current.text == "Булки"
        