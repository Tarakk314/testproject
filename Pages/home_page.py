from selenium.webdriver.common.by import By

from Pages.base_page import BasePage


class Homepage(BasePage):
    LANGUAGE_DROPDOWN = (By.ID,"en")
    HEADING_LABEL = (By.XPATH,"//h2[normalize-space()='Sign-In to Subrecipient Portal']")
    USERNAME_LABEL = (By.XPATH,"//label[@for='txtusername']")
    USERNAME_PLACEHOLDER = (By.ID,"txtusername")
    PASSWORD_LABEL = (By.XPATH,"//label[@for='txtpassword']")
    PASSWORD_PLACEHOLDER = (By.XPATH,"//input[@id='txtpassword']")
    REMEMBER_LABEL = (By.XPATH,"//label[normalize-space()='Remember Me']")

