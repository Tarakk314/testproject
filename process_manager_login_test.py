import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# tdd_file_path = r"C:\Users\Tarak K\Testdata\input-data\1.Salesforms_user _logindata.csv"
# data = pd.read_csv(tdd_file_path)
# data.columns = data.columns.str.strip()
# data['result'] = data['result'].astype(str)


driver = webdriver.Chrome(service = ChromeService(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 4)

driver.get("http://192.168.168.179/")
driver.maximize_window()
time.sleep(5)


