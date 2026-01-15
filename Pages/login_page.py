from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait

from Pages.base_page import BasePage

class LoginPage (BasePage):
    USERNAME_INPUT = (By.NAME, "Username")
    PASSWORD_INPUT = (By.NAME, "Password")
    LOGIN_BUTTON = (By.XPATH, "//input[@value='LOGIN']")

    def enter_username(self,username):
        username_input = self.wait_for_element(*self.USERNAME_INPUT)
        username_input.clear()
        username_input.send_keys(username)
    def enter_password(self,password):
        password_input = self.wait_for_element(*self.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)
    # def click_login_button(self):
    #     login_button = WebDriverWait(self.driver,10).until(EC.element_to_be_clickable((self.LOGIN_BUTTON)))
    #     login_button.click()

    def click_login_button(self):

            login_button = WebDriverWait(self.driver, 15).until(
                EC.element_to_be_clickable(self.LOGIN_BUTTON)  # Ensures it's clickable
            )
            login_button.click()



    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()







