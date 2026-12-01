from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
#from selenium.webdriver.support.wait import WebDriverWait
from locators import TAB_BUNS, TAB_SAUCES, TAB_FILLINGS
from utils import wait_and_check_button_text, check_tab_current

def test_of_transitions_tab_sauces(driver):
    wait_and_check_button_text(driver, (By.XPATH, TAB_SAUCES), 'Соусы', timeout=3)
    driver.find_element(By.XPATH, TAB_SAUCES).click()
    check_tab_current(driver, "Соусы")

def test_of_transitions_tab_fillings(driver):
    wait_and_check_button_text(driver, (By.XPATH, TAB_FILLINGS), 'Начинки', timeout=3)
    driver.find_element(By.XPATH, TAB_FILLINGS).click()
    check_tab_current(driver, "Начинки")

def test_of_transitions_tab_buns(driver):
    wait_and_check_button_text(driver, (By.XPATH, TAB_BUNS), 'Булки', timeout=3)
    #check_tab_current(driver, "Булки")
    driver.find_element(By.XPATH, TAB_SAUCES).click()
    check_tab_current(driver, "Соусы")
    driver.find_element(By.XPATH, TAB_BUNS).click()
    
    check_tab_current(driver, "Булки")
    