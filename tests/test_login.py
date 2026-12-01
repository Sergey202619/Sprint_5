from selenium.webdriver.common.by import By
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import BUTTON_LOGIN_ACCOUNT, BUTTON_ORDER, BUTTON_PERSONAL_CABINET, BUTTON_ENTRY,LINK_ENTER, LINK_TO_REGISTR, LINK_RESTORE_THE_PASSWORD
from utils import wait_and_check_button_text

def test_login_via_main_page_button(driver, fill_login_form):
    
    driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)

    fill_login_form()
      
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ORDER), 'Оформить заказ', timeout=3)

def test_login_via_personal_cabinet_button(driver, fill_login_form):
    
    driver.find_element(By.XPATH, BUTTON_PERSONAL_CABINET).click()
  
    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)

    fill_login_form()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ORDER), 'Оформить заказ', timeout=3)

def test_login_via_registration_form_button(driver, fill_login_form):
    driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()

    wait_and_check_button_text(driver, (By.XPATH, LINK_TO_REGISTR), 'Зарегистрироваться', timeout=3)
    driver.find_element(By.XPATH, LINK_TO_REGISTR).click()

    wait_and_check_button_text(driver, (By.XPATH, LINK_ENTER), 'Войти', timeout=3)
    driver.find_element(By.XPATH, LINK_ENTER).click()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)

    fill_login_form()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ORDER), 'Оформить заказ', timeout=3)

def test_login_via_password_recover_form_button(driver, fill_login_form):
    driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()

    wait_and_check_button_text(driver, (By.XPATH, LINK_RESTORE_THE_PASSWORD), 'Восстановить пароль', timeout=3)
    driver.find_element(By.XPATH, LINK_RESTORE_THE_PASSWORD).click()

    wait_and_check_button_text(driver, (By.XPATH, LINK_ENTER), 'Войти', timeout=3)
    driver.find_element(By.XPATH, LINK_ENTER).click()

    fill_login_form()

    wait_and_check_button_text(driver, (By.XPATH, BUTTON_ORDER), 'Оформить заказ', timeout=3)


