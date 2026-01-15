import time
import pytest
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

from Pages.login_page import LoginPage
from utils.csv_reader import CSVReader
from utils.csv_writer import CSVWriter


input_csv_path = r"C:\Users\Tarak K\Testdata\WCS\input\WCS_Reviewer_logindata.csv"
output_csv_path = r"C:\Users\Tarak K\Testdata\WCS_Reviewer_login_output\temp_reviewer_output"



@pytest.fixture(scope="module")
def driver():
    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(service=service)
    driver.get("https://qawcs.astirit.com/")
    driver.maximize_window()
    yield driver
    driver.quit()
@pytest.fixture(scope="module")
def login_page(driver):
    return LoginPage(driver)
@pytest.fixture(scope="module")
def csv_reader():
    return CSVReader(input_csv_path)
@pytest.fixture(scope="module")
def csv_writer():
    return CSVWriter(output_csv_path)

def test_user_login(driver,login_page,csv_reader,csv_writer):
    test_data = csv_reader.get_test_data()


    for index, data in enumerate(test_data, start=1):
        username = data["username"]
        password = data["password"]


        data["result"] = "Fail"
        data["description"] = ""


        error_messages = []
        if not username:
            error_messages.append("username")
        if not password:
            error_messages.append("password")

        if error_messages:
            data["description"] = f"Login Failed - Missing fields: {', '.join(error_messages)}"
            # print(f"Row {index}: Result: {data['result']}, {data['description']} - Username: {username or N/A} and Password:{password or N/A},")
            print(
                f"Row {index}: Result: {data['result']}, {data['description']} - Username: {username or 'N/A'}, Password: {password or 'N/A'}")
        else:
            try:

                login_page.enter_username(username)
                login_page.enter_password(password)
                time.sleep(1)
                login_page.click_login_button()
                time.sleep(5)


                try:
                    process_manager_heading = driver.find_element(By.XPATH, "//button[normalize-space()='Start a New Subaward']")
                    if process_manager_heading.is_displayed():
                        data["result"] = "Pass"
                        data["description"] = "Process Manager login successful"
                except NoSuchElementException:
                    try:
                        reviewer_heading = driver.find_element(By.XPATH, "//a[normalize-space()='Notification Center']")
                        if reviewer_heading.is_displayed():
                            data["result"] = "Pass"
                            data["description"] = "Reviewer login successful"
                    except NoSuchElementException:
                        data["description"] = "Login Failed - Invalid Credentials!"
            except Exception as e:
                data["description"] = f"Login Failed - Error: {str(e)}"

            print(f"Row {index}: Result: {data['result']}, {data['description']} - Username: {username}, Password: {password}")

            driver.get("https://qawcs.astirit.com/")

    csv_writer.write_results(test_data)

