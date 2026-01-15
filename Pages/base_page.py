from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
    def wait_for_element(self, by,value, timeout = 30):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((by, value)))

    def element_to_click(self,by,value,timeout = 10):
        return WebDriverWait(self.driver,timeout).until(EC.element_to_be_clickable((by, value)))

    def click(self, locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator)).click()

    def get_text(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator)).text

    def is_text_present(self, text):
        return text in self.driver.page_source



