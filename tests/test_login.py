from selenium.webdriver.common.by import By
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import BUTTON_LOGIN_ACCOUNT, BUTTON_ORDER, BUTTON_PERSONAL_CABINET, BUTTON_ENTRY,LINK_ENTER, LINK_TO_REGISTR, LINK_RESTORE_THE_PASSWORD
from utils import wait_and_check_button_text, fill_login_form

class TestLogin:
    def test_login_via_main_page_button(self, driver):
        
        driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()

        wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)

        fill_login_form(driver)
                
        element = WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, BUTTON_ORDER)))
        assert element.is_displayed()

    def test_login_via_personal_cabinet_button(self, driver):
        
        driver.find_element(By.XPATH, BUTTON_PERSONAL_CABINET).click()
    
        wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)

        fill_login_form(driver)

        element = WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, BUTTON_ORDER)))
        assert element.is_displayed()
        

    def test_login_via_registration_form_button(self, driver):
        driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()

        wait_and_check_button_text(driver, (By.XPATH, LINK_TO_REGISTR), 'Зарегистрироваться', timeout=3)
        driver.find_element(By.XPATH, LINK_TO_REGISTR).click()

        wait_and_check_button_text(driver, (By.XPATH, LINK_ENTER), 'Войти', timeout=3)
        driver.find_element(By.XPATH, LINK_ENTER).click()

        wait_and_check_button_text(driver, (By.XPATH, BUTTON_ENTRY), 'Войти', timeout=3)

        fill_login_form(driver)

        element = WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, BUTTON_ORDER)))
        assert element.is_displayed()
        

    def test_login_via_password_recover_form_button(self, driver):
        driver.find_element(By.XPATH, BUTTON_LOGIN_ACCOUNT).click()

        wait_and_check_button_text(driver, (By.XPATH, LINK_RESTORE_THE_PASSWORD), 'Восстановить пароль', timeout=3)
        driver.find_element(By.XPATH, LINK_RESTORE_THE_PASSWORD).click()

        wait_and_check_button_text(driver, (By.XPATH, LINK_ENTER), 'Войти', timeout=3)
        driver.find_element(By.XPATH, LINK_ENTER).click()

        fill_login_form(driver)

        element = WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.XPATH, BUTTON_ORDER)))
        assert element.is_displayed()        


