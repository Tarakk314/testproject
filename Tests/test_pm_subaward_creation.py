import logging
import os
import time
from asyncio import timeout
from datetime import datetime
from time import sleep
import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from Pages.base_page import BasePage
from Pages.login_page import LoginPage
from utils.csv_reader import CSVReader
from utils.csv_writer import CSVWriter
from Pages.pm_subaward_creation_page import ProcessManagerPage

input_csv_path = r"C:\Users\Tarak K\Testdata\WCS\input\2.Process Manager_inputs data.csv"
output_csv_path = r"C:\Users\Tarak K\Testdata\WCS\output\2.Process Manager_output data.csv"

# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)


@pytest.fixture(scope="module")
def driver():
    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(service=service)
    driver.get("https://qawcs.astirit.com/")
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="module")
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("tarakastir@gmail.com")
    login_page.enter_password("Password#1")
    login_page.click_login_button()
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading"))
    )
    time.sleep(2)
    return driver


@pytest.fixture(scope="module")
def process_manager_page(logged_in_driver):
    return ProcessManagerPage(logged_in_driver)

@pytest.fixture(scope="module")
def csv_reader():
    return CSVReader(input_csv_path)

@pytest.fixture(scope="module")
def csv_writer():
    return CSVWriter(output_csv_path)


def validate_input_data(data):
    error_messages = []
    required_fields = ["grant_code", "fund_code", "prime_award_no", "wbs_element", "reviewer", "grant_name", "donor", "managing_cost_center", "organization_name", "description",
                       "selection1","selection2","selection3","selection4","selection5","selection6","selection7","selection8","selection9","selection10","selection11","selection12",
                       "selection13","selection14","determination","justification","ps_amount","ps_title","subrecipient_email","ps_type"]

    for field in required_fields:
        if not data.get(field):
            error_messages.append(field)
    return error_messages

# def wait_and_scroll(driver,by,value):
#     element = WebDriverWait(driver,10).until(EC.visibility_of_element_located((by,value)))
#     driver.execute_script("arguments[0].scrollIntoView();", element)
#     return element

def create_subaward(driver, process_manager_page, data):
    # logger.info("creating a new subaward for grant code: %s", data["grant_code"])

    process_manager_page.click_on_create_new_subaward()

    process_manager_page.enter_grant_code(data["grant_code"])
    # process_manager_page.verify_fund_code(data["fund_code"])
    # process_manager_page.verify_prime_award_no(data["prime_award_no"])
    process_manager_page.enter_wbs_element(data["wbs_element"])
    time.sleep(1)
    process_manager_page.select_reviewer(data["reviewer"])
    # process_manager_page.verify_grant_name(data["grant_name"])
    # process_manager_page.verify_donor(data["donor"])
    # process_manager_page.verify_managing_cost_center(data["managing_cost_center"])
    process_manager_page.select_organizations_name(data["organization_name"])
    process_manager_page.select_fcdo(data["fcdo"])

    driver.execute_script("document.body.style.zoom='80%'")
    time.sleep(1)
    process_manager_page.click_save()


    WebDriverWait(driver,20).until(EC.presence_of_element_located((By.ID,"M_inlineRadio9")))
    process_manager_page.enter_description(data["description"])
    process_manager_page.select_statement1(data["selection1"])
    process_manager_page.select_statement2(data["selection2"])
    # wait_and_scroll(driver,By.ID,"M_inlineRadio9")
    radio4 = driver.find_element(By.ID, "M_inlineRadio9")
    driver.execute_script("arguments[0].scrollIntoView();", radio4)
    time.sleep(0.5)

    process_manager_page.select_statement3(data["selection3"])
    process_manager_page.select_statement4(data["selection4"])
    process_manager_page.select_statement5(data["selection5"])
    process_manager_page.select_statement6(data["selection6"])
    process_manager_page.select_statement7(data["selection7"])
    process_manager_page.select_statement8(data["selection8"])
    # wait_and_scroll(driver,By.ID,"M_inlineRadio24")
    radio11 = driver.find_element(By.ID, "M_inlineRadio24")
    driver.execute_script("arguments[0].scrollIntoView();", radio11)
    time.sleep(0.5)
    process_manager_page.select_statement9(data["selection9"])
    process_manager_page.select_statement10(data["selection10"])
    process_manager_page.select_statement11(data["selection11"])
    process_manager_page.select_statement12(data["selection12"])
    # wait_and_scroll(driver,By.ID,"btnSave")
    save_btn = driver.find_element(By.ID, "btnSave")
    driver.execute_script("arguments[0].scrollIntoView();", save_btn)
    time.sleep(0.5)
    process_manager_page.select_statement13(data["selection13"])
    process_manager_page.select_statement14(data["selection14"])
    process_manager_page.select_determination(data["determination"])
    process_manager_page.enter_justification(data["justification"])
    driver.execute_script("document.body.style.zoom = '90%'")
    time.sleep(2)
    process_manager_page.click_on_save()
    time.sleep(2)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading"))
    )
    process_manager_page.enter_proposed_subaward_amount(data["ps_amount"])
    process_manager_page.enter_proposed_subaward_title(data["ps_title"])
    process_manager_page.enter_subrecipient_email(data["subrecipient_email"])
    process_manager_page.select_subaward_type(data["ps_type"])
    process_manager_page.validate_name_and_date()
    process_manager_page.click_submit_button()






def test_process_manager(logged_in_driver,process_manager_page,csv_reader,csv_writer):
    test_data = csv_reader.get_test_data()

    for index, data in enumerate(test_data, start=1):
        error_messages = validate_input_data(data)
        if error_messages:
            data["result"] = "Fail"
            data["result_description"] = f"Not Saved - Missing fields: {', '.join(error_messages)}"
            print(f"Row {index}: Result: {data['result']}, {data['result_description']}")
        else:
            try:
                create_subaward(logged_in_driver,process_manager_page,data)
                WebDriverWait(logged_in_driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#successMessage")))
                subaward_code = process_manager_page.get_subaward_code_pm()
                print(f"Subaward Code : {subaward_code}")
                data["result"] = "Pass"
                data["result_description"] = "Subrecipient vs. Contractor Assessment Form Submitted Successfully!"
                data["subaward_code"] = subaward_code
                print(f"result_description")
            except Exception as e:
                timestamp =datetime.now().strftime("%m/%d/%Y")
                screenshot_name = f"screenshot_row{index}_{timestamp}.png"
                screenshot_path = os.path.join(r"C:\Users\Tarak K\Testdata\WCS\screenshots",screenshot_name)
                os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
                logged_in_driver.save_screenshot(screenshot_path)

                data["result"] = "Fail"
                data["result_description"] = f"Not Saved - Error: {str(e)}"
            print(f"Row {index}: Result: {data['result']}, {data['result_description']}")

    csv_writer.write_results(test_data)


#
# import logging
# import os
# import time
# from time import sleep
# import pytest
# from selenium import webdriver
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.wait import WebDriverWait
# from webdriver_manager.chrome import ChromeDriverManager
#
# from Pages.base_page import BasePage
# from Pages.login_page import LoginPage
# from utils.csv_reader import CSVReader
# from utils.csv_writer import CSVWriter
# from Pages.pm_subaward_creation import ProcessManagerPage
#
# input_csv_path = r"C:\Users\Tarak K\Testdata\WCS\input\2.Process Manager_inputs data.csv"
# output_csv_path = r"C:\Users\Tarak K\Testdata\WCS\output\2.Process Manager_output data.csv"
# screenshots_path = r"C:\Users\Tarak K\Testdata\WCS\screenshots"
# os.makedirs(screenshots_path, exist_ok=True)
#
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)
#
#
# @pytest.fixture(scope="module")
# def driver():
#     service = Service(ChromeDriverManager().install())
#     driver = webdriver.Chrome(service=service)
#     driver.get("http://192.168.168.179/")
#     driver.set_window_size(1400, 1000)
#     yield driver
#     driver.quit()
#
#
# @pytest.fixture(scope="module")
# def logged_in_driver(driver):
#     login_page = LoginPage(driver)
#     login_page.enter_username("ramaddala@astiranalytics.com")
#     login_page.enter_password("Password#1")
#     login_page.click_login_button()
#     WebDriverWait(driver, 30).until(
#         EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading"))
#     )
#     return driver
#
#
# @pytest.fixture(scope="module")
# def process_manager_page(logged_in_driver):
#     return ProcessManagerPage(logged_in_driver)
#
#
# @pytest.fixture(scope="module")
# def csv_reader():
#     return CSVReader(input_csv_path)
#
#
# @pytest.fixture(scope="module")
# def csv_writer():
#     return CSVWriter(output_csv_path)
#
#
# def validate_input_data(data):
#     error_messages = []
#     required_fields = [
#         "grant_code", "fund_code", "prime_award_no", "wbs_element", "reviewer",
#         "grant_name", "donor", "managing_cost_center", "organization_name", "description",
#         "selection1", "selection2", "selection3", "selection4", "selection5", "selection6",
#         "selection7", "selection8", "selection9", "selection10", "selection11", "selection12",
#         "selection13", "selection14", "determination", "justification", "ps_amount",
#         "ps_title", "subrecipient_email", "ps_type"
#     ]
#     for field in required_fields:
#         if not data.get(field):
#             error_messages.append(field)
#     return error_messages
#
#
# def wait_and_scroll(driver, by, value, timeout_sec=10):
#     element = WebDriverWait(driver, timeout_sec).until(EC.visibility_of_element_located((by, value)))
#     driver.execute_script("arguments[0].scrollIntoView();", element)
#     return element
#
#
# def take_screenshot(driver, filename):
#     path = os.path.join(screenshots_path, filename)
#     driver.save_screenshot(path)
#
#
# def create_subaward(driver, process_manager_page, data, row_index):
#     logger.info("Creating a new subaward for grant code: %s", data["grant_code"])
#     process_manager_page.click_on_create_new_subaward()
#     process_manager_page.enter_grant_code(data["grant_code"])
#     process_manager_page.enter_wbs_element(data["wbs_element"])
#     process_manager_page.select_reviewer(data["reviewer"])
#     process_manager_page.select_organizations_name(data["organization_name"])
#     process_manager_page.select_fcdo(data["fcdo"])
#     process_manager_page.enter_description(data["description"])
#
#     driver.execute_script("document.body.style.zoom='80%'")
#     wait_and_scroll(driver, By.ID, "btnSave")
#     process_manager_page.click_save()
#
#     WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "M_inlineRadio9")))
#
#     for i in range(1, 15):
#         method = getattr(process_manager_page, f"select_statement{i}")
#         method(data[f"selection{i}"])
#         wait_and_scroll(driver, By.ID, f"M_inlineRadio{(i * 3) if i < 9 else i + 15}")  # Adjust ID scroll logic as needed
#
#     wait_and_scroll(driver, By.ID, "btnSave")
#     process_manager_page.select_determination(data["determination"])
#     process_manager_page.enter_justification(data["justification"])
#     driver.execute_script("document.body.style.zoom = '90%'")
#
#     process_manager_page.click_on_save()
#
#     WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading"))
#     )
#
#     process_manager_page.enter_proposed_subaward_amount(data["ps_amount"])
#     process_manager_page.enter_proposed_subaward_title(data["ps_title"])
#     process_manager_page.enter_subrecipient_email(data["subrecipient_email"])
#     process_manager_page.select_subaward_type(data["ps_type"])
#     process_manager_page.validate_name_and_date()
#     process_manager_page.click_submit_button()
#
#     WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.CSS_SELECTOR, "#successMessage"))
#     )
#
#
# def test_process_manager(logged_in_driver, process_manager_page, csv_reader, csv_writer):
#     test_data = csv_reader.get_test_data()
#
#     for index, data in enumerate(test_data, start=1):
#         error_messages = validate_input_data(data)
#         if error_messages:
#             data["result"] = "Fail"
#             data["result_description"] = f"Not Saved - Missing fields: {', '.join(error_messages)}"
#             logger.info(f"Row {index}: {data['result_description']}")
#         else:
#             try:
#                 create_subaward(logged_in_driver, process_manager_page, data, index)
#                 WebDriverWait(logged_in_driver, 10).until(
#                     EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading"))
#                 )
#                 data["result"] = "Pass"
#                 data["result_description"] = "Navigated to next step"
#                 logger.info(f"Row {index}: Success - {data['result_description']}")
#             except Exception as e:
#                 data["result"] = "Fail"
#                 data["result_description"] = f"Not Saved - Error: {str(e)}"
#                 take_screenshot(logged_in_driver, f"failure_row_{index}.png")
#                 logger.error(f"Row {index} failed with exception: {e}")
#
#     csv_writer.write_results(test_data)
