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


from Pages.login_page import LoginPage
from Pages.pm_subaward_creation_page import ProcessManagerPage
from utils.csv_reader import CSVReader
from utils.csv_writer import CSVWriter
from Pages.reviewer_page import ReviewerPage
from Tests.test_pm_subaward_creation import test_process_manager

input_csv_path = r"C:\Users\Tarak K\Testdata\WCS\output\2.Process Manager_output data.csv"
output_csv_path = r"C:\Users\Tarak K\Testdata\WCS\output\3.reviewer_output data.csv"

@pytest.fixture(scope="module")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get("http://192.168.168.179/")
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="module")
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("tarakk0327@gmail.com")
    login_page.enter_password("Password#1")
    login_page.click_login_button()
    WebDriverWait(driver,10).until(EC.presence_of_element_located
                                   ((By.XPATH,"//a[normalize-space()='Notification Center']")))
    time.sleep(2)
    return driver

@pytest.fixture
def process_manager_page(logged_in_driver):
    return ProcessManagerPage(logged_in_driver)

@pytest.fixture(scope="module")
def reviewer_page(logged_in_driver):
    return ReviewerPage(logged_in_driver)

@pytest.fixture(scope="module")
def csv_reader():
    return CSVReader(input_csv_path)

@pytest.fixture(scope="module")
def csv_writer():
    return CSVWriter(output_csv_path)

def test_review_subaward(logged_in_driver, reviewer_page, csv_reader, csv_writer):
    reviewer_page.click_on_review_needed()
    WebDriverWait(logged_in_driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR,".tittle_heading")))

    expected_data_list = csv_reader.get_test_data()
    actual_data = reviewer_page.get_reviewer_page_data()

    for expected_data in expected_data_list:
        if expected_data["Subaward Code"] == actual_data["Subaward Code"]:
            mismatches = {}
            for key in expected_data:
                if key in actual_data:
                    if expected_data[key].strip() != actual_data[key].strip():
                        mismatches[key] = {
                            "expected": expected_data[key],
                            "actual": actual_data[key]
                        }

            reviewer_comment = "Match" if not mismatches else f"Mismatch found in fields: {list(mismatches.keys())}"
            actual_data["reviewer_comments"] = reviewer_comment
            csv_writer.write_results(actual_data)
            break
    else:
        logging.warning("Subaward not found in expected data list.")
#

# def test_review_subaward(logged_in_driver, reviewer_page, csv_reader, csv_writer):
#     expected_data_list = csv_reader.get_test_data()
#
#     for expected_data in expected_data_list:
#         target_code = expected_data["Subaward Code"].strip()
#
#         if reviewer_page.click_on_review_needed(target_code):
#             actual_data = reviewer_page.get_reviewer_page_data()
#             mismatches = {}
#
#             for key in expected_data:
#                 if key in actual_data and expected_data[key].strip() != actual_data[key].strip():
#                     mismatches[key] = {
#                         "expected": expected_data[key],
#                         "actual": actual_data[key]
#                     }
#
#             actual_data["reviewer_comments"] = "Match" if not mismatches else f"Mismatch in: {list(mismatches.keys())}"
#             csv_writer.write_results(actual_data)
#             reviewer_page.click_save_button()
#         else:
#             print(f"[SKIP] Subaward {target_code} not found on reviewer page.")
