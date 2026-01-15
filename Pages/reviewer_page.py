

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Pages.pm_subaward_creation_page import ProcessManagerPage
from Pages.login_page import LoginPage
from Pages.pm_subaward_creation_page import ProcessManagerPage


class ReviewerPage(ProcessManagerPage):
    R_SUBAWARD_CODE_LOCATOR = (By.XPATH, "//tbody/tr[1]/td[1]/a[1]")
    REVIEW_NEEDED_FIELD = (By.XPATH, "//tbody/tr[1]/td[12]/a[1]")
    R_GRANT_CODE_FIELD = (By.CSS_SELECTOR,"#M_txtgrantcode")
    R_FUND_CODE_FIELD = (By.NAME, "FundCode")
    R_PRIME_AWARD_NO_FIELD = (By.NAME, "PrimeAwardNumber")
    R_WBS_ELEMENT_FIELD = (By.NAME, "WBSElement")
    R_REVIEWER_FIELD = (By.NAME, "ReviewerId")
    R_GRANT_NAME_FIELD = (By.NAME, "GrantName")
    R_DONOR_FIELD = (By.NAME, "Donor")
    R_MANAGING_COST_CENTER_FIELD = (By.ID, "select2-M_drpcostcenter-container")
    R_MCC_SUB_FIELD = (By.XPATH, "//input[@aria-label='Search']")
    R_ORGANIZATIONS_NAME_FIELD = (By.ID, "select2-M_drporganization-container")
    R_ORN_SUB_FIELD = (By.CSS_SELECTOR, "input[aria-label='Search']")
    R_FCDO_RADIO_YES = (By.CSS_SELECTOR, "#M_radioFCDOYes")
    R_FCDO_RADIO_NO = (By.CSS_SELECTOR, "#M_radioFCDONo")
    R_DESCRIPTION_OF_ACTIVITIES_FIELD = (By.NAME, "Description")
    R_SAVE_BUTTON = (By.ID, "btnSave")
    R_BACK_BUTTON = (By.ID, "btnClear")
    R_RADIO_BUTTON_1YES = (By.CSS_SELECTOR, "#M_inlineRadio1")
    R_RADIO_BUTTON_1NO = (By.CSS_SELECTOR, "#M_inlineRadio2")
    R_RADIO_BUTTON_2YES = (By.CSS_SELECTOR, "#M_inlineRadio3")
    R_RADIO_BUTTON_2NO = (By.CSS_SELECTOR, "#M_inlineRadio4")
    R_RADIO_BUTTON_3YES = (By.CSS_SELECTOR, "#M_inlineRadio5")
    R_RADIO_BUTTON_3NO = (By.CSS_SELECTOR, "#M_inlineRadio6")
    R_RADIO_BUTTON_4YES = (By.CSS_SELECTOR, "#M_inlineRadio7")
    R_RADIO_BUTTON_4NO = (By.CSS_SELECTOR, "#M_inlineRadio8")
    R_RADIO_BUTTON_5YES = (By.CSS_SELECTOR, "#M_inlineRadio9")
    R_RADIO_BUTTON_5NO = (By.CSS_SELECTOR, "#M_inlineRadio10")
    R_RADIO_BUTTON_6YES = (By.CSS_SELECTOR, "#M_inlineRadio11")
    R_RADIO_BUTTON_6NO = (By.CSS_SELECTOR, "#M_inlineRadio12")
    R_RADIO_BUTTON_7YES = (By.CSS_SELECTOR, "#M_inlineRadio13")
    R_RADIO_BUTTON_7NO = (By.CSS_SELECTOR, "#M_inlineRadio14")
    R_RADIO_BUTTON_8YES = (By.CSS_SELECTOR, "#M_inlineRadio15")
    R_RADIO_BUTTON_8NO = (By.CSS_SELECTOR, "#M_inlineRadio16")
    R_RADIO_BUTTON_9YES = (By.CSS_SELECTOR, "#M_inlineRadio17")
    R_RADIO_BUTTON_9NO = (By.CSS_SELECTOR, "#M_inlineRadio18")
    R_RADIO_BUTTON_10YES = (By.CSS_SELECTOR, "#M_inlineRadio19")
    R_RADIO_BUTTON_10NO = (By.CSS_SELECTOR, "#M_inlineRadio20")
    R_RADIO_BUTTON_11YES = (By.CSS_SELECTOR, "#M_inlineRadio21")
    R_RADIO_BUTTON_11NO = (By.CSS_SELECTOR, "#M_inlineRadio22")
    R_RADIO_BUTTON_12YES = (By.CSS_SELECTOR, "#M_inlineRadio23")
    R_RADIO_BUTTON_12NO = (By.CSS_SELECTOR, "#M_inlineRadio24")
    R_RADIO_BUTTON_13YES = (By.CSS_SELECTOR, "#M_inlineRadio25")
    R_RADIO_BUTTON_13NO = (By.CSS_SELECTOR, "#M_inlineRadio26")
    R_RADIO_BUTTON_14YES = (By.CSS_SELECTOR, "#M_inlineRadio27")
    R_RADIO_BUTTON_14NO = (By.CSS_SELECTOR, "#M_inlineRadio28")
    R_RADIO_BUTTON_SUBRECIPIENT = (By.CSS_SELECTOR, "#M_inlineRadio29")
    R_RADIO_BUTTON_CONTRACTOR = (By.CSS_SELECTOR, "#M_inlineRadio30")
    R_JUSTIFICATION_FIELD = (By.CSS_SELECTOR, "#txtuseofjudgement")
    R_SAVE_2_BUTTON = (By.CSS_SELECTOR, "#btnSave")
    R_BACK_2_BUTTON = (By.CSS_SELECTOR, "#btnClear")
    R_PROPOSED_SUBAWARD_AMOUNT = (By.CSS_SELECTOR, "#M_txtsubawardamount")
    R_PROPOSED_SUBAWARD_TITLE = (By.CSS_SELECTOR, "#M_txtsubawardtitle")
    R_SUBRECIPIENT_EMAIL = (By.CSS_SELECTOR, "#M_txtsubrecipientemail")
    R_PROPOSED_SUBAWARD_TYPE = (By.CSS_SELECTOR, "#M_drpsubawardtype")
    R_FSQ_RB_GRM = (By.ID, "option1")
    R_FSQ_RB_HR = (By.ID, "option2")
    R_FSQ_RB_AF = (By.ID, "option3")
    R_FSQ_RB_AD = (By.ID, "option4")
    R_FSQ_RB_PST = (By.ID, "option5")
    R_FSQ_RB_CEB = (By.ID, "option6")
    R_PREPARED_BY_NAME = (By.ID, "M_txtpreparedsignature")
    R_PREPARED_BY_DATE = (By.ID, "M_txtprepareddate")


    def get_subaward_code_reviewer(self):
        subaward_code_field = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.SUBAWARD_CODE_LOCATOR))
        subaward_code_reviewer = subaward_code_field.text.strip()
        print(f"Subaward Code found: {subaward_code_reviewer}")
        return subaward_code_reviewer


    def click_on_review_needed(self):
        try:
            review_needed_action = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.REVIEW_NEEDED_FIELD))
            reviewer_subaward_code = self.get_subaward_code_reviewer()
            pm_subaward_code = ProcessManagerPage.get_subaward_code_pm(self)

            if reviewer_subaward_code == pm_subaward_code:
                review_needed_action.click()
                # WebDriverWait(self.driver, 10).until(
                #     EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading")))
            else:
                print(f"Mismatch in subaward codes: Reviewer ({reviewer_subaward_code}) != PM ({pm_subaward_code})")
        except Exception as e:
            print(f"Error in click_on_review_needed: {e}")

    def get_reviewer_page_data(self):

        def is_radio_selected(locator):
            return self.driver.find_element(*locator).is_selected()

        def get_selected_radio(yes_locator, no_locator):
            if is_radio_selected(yes_locator):
                return "Yes"
            elif is_radio_selected(no_locator):
                return "No"
            return "Not Selected"

        def get_selected_type(locator1, locator2):
            if is_radio_selected(locator1):
                return "Subrecipient"
            elif is_radio_selected(locator2):
                return "Contractor"
            return "Not Selected"

        def get_selected_fsq(self):

            try:
                subaward_amount = self.driver.find_element(*self.R_PROPOSED_SUBAWARD_AMOUNT)
                subaward_type = self.driver.find_element(*self.R_PROPOSED_SUBAWARD_TYPE)

                amount = float(subaward_amount.get_attribute("value").replace(",", "").strip() or 0)
                subaward_type = subaward_type.get_attribute("value").strip()

                selected_radios = []

                # Define logic based on amount and type
                if amount > 25000 and subaward_type.lower() == "cost reimbursement":
                    # All radios except PST should be selected
                    for locator, label in [
                        (self.R_FSQ_RB_GRM, "GRM"),
                        (self.R_FSQ_RB_HR, "HR"),
                        (self.R_FSQ_RB_AF, "AF"),
                        (self.R_FSQ_RB_AD, "AD"),
                        (self.R_FSQ_RB_CEB, "CEB"),
                    ]:
                        if self.driver.find_element(*locator).is_selected():
                            selected_radios.append(label)
                    return ", ".join(selected_radios)

                elif amount > 25000 and subaward_type.lower() == "fixed amount":
                    # Only GRM and CEB should be selected
                    for locator, label in [
                        (self.R_FSQ_RB_GRM, "GRM"),
                        (self.R_FSQ_RB_CEB, "CEB"),
                    ]:
                        if self.driver.find_element(*locator).is_selected():
                            selected_radios.append(label)
                    return ", ".join(selected_radios)

                else:
                    # amount ≤ 25000 → Only GRM and CEB should be selected
                    for locator, label in [
                        (self.R_FSQ_RB_GRM, "GRM"),
                        (self.R_FSQ_RB_CEB, "CEB"),
                    ]:
                        if self.driver.find_element(*locator).is_selected():
                            selected_radios.append(label)
                    return ", ".join(selected_radios)

            except Exception as e:
                print(f"Error in get_selected_fsq: {e}")
                return "Error"

        return {
            "Grant Code": self.driver.find_element(*self.R_GRANT_CODE_FIELD).get_attribute("value").strip(),
            "Fund Code": self.driver.find_element(*self.R_FUND_CODE_FIELD).get_attribute("value").strip(),
            "Prime Award No": self.driver.find_element(*self.R_PRIME_AWARD_NO_FIELD).get_attribute("value").strip(),
            "WBS Element": self.driver.find_element(*self.R_WBS_ELEMENT_FIELD).get_attribute("value").strip(),
            "Reviewer": self.driver.find_element(*self.R_REVIEWER_FIELD).get_attribute("value").strip(),
            "Grant Name": self.driver.find_element(*self.R_GRANT_NAME_FIELD).get_attribute("value").strip(),
            "Donor": self.driver.find_element(*self.R_DONOR_FIELD).get_attribute("value").strip(),
            "Managing Cost Center": self.driver.find_element(*self.R_MANAGING_COST_CENTER_FIELD).text.strip(),
            "Organization Name": self.driver.find_element(*self.R_ORGANIZATIONS_NAME_FIELD).text.strip(),
            "Description of Activities": self.driver.find_element(
                *self.R_DESCRIPTION_OF_ACTIVITIES_FIELD).get_attribute("value").strip(),
            "Justification": self.driver.find_element(*self.R_JUSTIFICATION_FIELD).get_attribute("value").strip(),
            "Proposed Subaward Amount": self.driver.find_element(*self.R_PROPOSED_SUBAWARD_AMOUNT).get_attribute(
                "value").strip(),
            "Proposed Subaward Title": self.driver.find_element(*self.R_PROPOSED_SUBAWARD_TITLE).get_attribute(
                "value").strip(),
            "Subrecipient Email": self.driver.find_element(*self.R_SUBRECIPIENT_EMAIL).get_attribute("value").strip(),
            "Proposed Subaward Type": self.driver.find_element(*self.R_PROPOSED_SUBAWARD_TYPE).get_attribute(
                "value").strip(),
            "Prepared By Name": self.driver.find_element(*self.R_PREPARED_BY_NAME).get_attribute("value").strip(),
            "Prepared By Date": self.driver.find_element(*self.R_PREPARED_BY_DATE).get_attribute("value").strip(),


            "FCDO Applicable": get_selected_radio(self.R_FCDO_RADIO_YES, self.R_FCDO_RADIO_NO),
            "Radio 1": get_selected_radio(self.R_RADIO_BUTTON_1YES, self.R_RADIO_BUTTON_1NO),
            "Radio 2": get_selected_radio(self.R_RADIO_BUTTON_2YES, self.R_RADIO_BUTTON_2NO),
            "Radio 3": get_selected_radio(self.R_RADIO_BUTTON_3YES, self.R_RADIO_BUTTON_3NO),
            "Radio 4": get_selected_radio(self.R_RADIO_BUTTON_4YES, self.R_RADIO_BUTTON_4NO),
            "Radio 5": get_selected_radio(self.R_RADIO_BUTTON_5YES, self.R_RADIO_BUTTON_5NO),
            "Radio 6": get_selected_radio(self.R_RADIO_BUTTON_6YES, self.R_RADIO_BUTTON_6NO),
            "Radio 7": get_selected_radio(self.R_RADIO_BUTTON_7YES, self.R_RADIO_BUTTON_7NO),
            "Radio 8": get_selected_radio(self.R_RADIO_BUTTON_8YES, self.R_RADIO_BUTTON_8NO),
            "Radio 9": get_selected_radio(self.R_RADIO_BUTTON_9YES, self.R_RADIO_BUTTON_9NO),
            "Radio 10": get_selected_radio(self.R_RADIO_BUTTON_10YES, self.R_RADIO_BUTTON_10NO),
            "Radio 11": get_selected_radio(self.R_RADIO_BUTTON_11YES, self.R_RADIO_BUTTON_11NO),
            "Radio 12": get_selected_radio(self.R_RADIO_BUTTON_12YES, self.R_RADIO_BUTTON_12NO),
            "Radio 13": get_selected_radio(self.R_RADIO_BUTTON_13YES, self.R_RADIO_BUTTON_13NO),
            "Radio 14": get_selected_radio(self.R_RADIO_BUTTON_14YES, self.R_RADIO_BUTTON_14NO),

            "Subrecipient or Contractor": get_selected_type(self.R_RADIO_BUTTON_SUBRECIPIENT,
                                                            self.R_RADIO_BUTTON_CONTRACTOR),
            "Functional Support Questionnaire": get_selected_fsq()
        }


# def click_on_review_needed(self, target_subaward_code):
#     try:
#         cards = WebDriverWait(self.driver, 10).until(
#             EC.presence_of_all_elements_located(self.SUBAWARD_CARDS)
#         )
#         for card in cards:
#             code_element = card.find_element(*self.SUBAWARD_CODE_LOCATOR)
#             reviewer_subaward_code = code_element.text.strip()
#
#             pm_subaward_code = ProcessManagerPage.get_subaward_code_pm(self)
#
#             if reviewer_subaward_code == target_subaward_code == pm_subaward_code:
#                 review_button = card.find_element(*self.REVIEW_NEEDED_BUTTON)
#                 review_button.click()
#                 WebDriverWait(self.driver, 10).until(
#                     EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading"))
#                 )
#                 print(f"Clicked 'Review Needed' for Subaward Code: {reviewer_subaward_code}")
#                 return True
#             else:
#                 print(f"Skipping card - Subaward Code mismatch: Reviewer ({reviewer_subaward_code}) != "
#                       f"Target ({target_subaward_code}) or PM ({pm_subaward_code})")
#         print(f"No matching subaward found for code: {target_subaward_code}")
#         return False
#     except Exception as e:
#         print(f"Error in click_on_review_needed: {e}")
#         return False
#
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# from Pages.pm_subaward_creation_page import ProcessManagerPage
# from Pages.login_page import LoginPage
#
#
# class ReviewerPage(ProcessManagerPage):
#     SUBAWARD_CODE_LOCATOR = (By.XPATH, "//tbody/tr[1]/td[1]/a[1]")
#     REVIEW_NEEDED_FIELD = (By.XPATH, "//tbody/tr[1]/td[1]/a[1]")
#     R_GRANT_CODE_FIELD = (By.CSS_SELECTOR, "#M_txtgrantcode")
#     R_FUND_CODE_FIELD = (By.NAME, "FundCode")
#     R_PRIME_AWARD_NO_FIELD = (By.NAME, "PrimeAwardNumber")
#     R_WBS_ELEMENT_FIELD = (By.NAME, "WBSElement")
#     R_REVIEWER_FIELD = (By.NAME, "ReviewerId")
#     R_GRANT_NAME_FIELD = (By.NAME, "GrantName")
#     R_DONOR_FIELD = (By.NAME, "Donor")
#     R_MANAGING_COST_CENTER_FIELD = (By.ID, "select2-M_drpcostcenter-container")
#     R_MCC_SUB_FIELD = (By.XPATH, "//input[@aria-label='Search']")
#     R_ORGANIZATIONS_NAME_FIELD = (By.ID, "select2-M_drporganization-container")
#     R_ORN_SUB_FIELD = (By.CSS_SELECTOR, "input[aria-label='Search']")
#     R_FCDO_RADIO_YES = (By.CSS_SELECTOR, "#M_radioFCDOYes")
#     R_FCDO_RADIO_NO = (By.CSS_SELECTOR, "#M_radioFCDONo")
#     R_DESCRIPTION_OF_ACTIVITIES_FIELD = (By.NAME, "Description")
#     R_SAVE_BUTTON = (By.ID, "btnSave")
#     R_BACK_BUTTON = (By.ID, "btnClear")
#     R_RADIO_BUTTON_1YES = (By.CSS_SELECTOR, "#M_inlineRadio1")
#     R_RADIO_BUTTON_1NO = (By.CSS_SELECTOR, "#M_inlineRadio2")
#     R_RADIO_BUTTON_2YES = (By.CSS_SELECTOR, "#M_inlineRadio3")
#     R_RADIO_BUTTON_2NO = (By.CSS_SELECTOR, "#M_inlineRadio4")
#     R_RADIO_BUTTON_3YES = (By.CSS_SELECTOR, "#M_inlineRadio5")
#     R_RADIO_BUTTON_3NO = (By.CSS_SELECTOR, "#M_inlineRadio6")
#     R_RADIO_BUTTON_4YES = (By.CSS_SELECTOR, "#M_inlineRadio7")
#     R_RADIO_BUTTON_4NO = (By.CSS_SELECTOR, "#M_inlineRadio8")
#     R_RADIO_BUTTON_5YES = (By.CSS_SELECTOR, "#M_inlineRadio9")
#     R_RADIO_BUTTON_5NO = (By.CSS_SELECTOR, "#M_inlineRadio10")
#     R_RADIO_BUTTON_6YES = (By.CSS_SELECTOR, "#M_inlineRadio11")
#     R_RADIO_BUTTON_6NO = (By.CSS_SELECTOR, "#M_inlineRadio12")
#     R_RADIO_BUTTON_7YES = (By.CSS_SELECTOR, "#M_inlineRadio13")
#     R_RADIO_BUTTON_7NO = (By.CSS_SELECTOR, "#M_inlineRadio14")
#     R_RADIO_BUTTON_8YES = (By.CSS_SELECTOR, "#M_inlineRadio15")
#     R_RADIO_BUTTON_8NO = (By.CSS_SELECTOR, "#M_inlineRadio16")
#     R_RADIO_BUTTON_9YES = (By.CSS_SELECTOR, "#M_inlineRadio17")
#     R_RADIO_BUTTON_9NO = (By.CSS_SELECTOR, "#M_inlineRadio18")
#     R_RADIO_BUTTON_10YES = (By.CSS_SELECTOR, "#M_inlineRadio19")
#     R_RADIO_BUTTON_10NO = (By.CSS_SELECTOR, "#M_inlineRadio20")
#     R_RADIO_BUTTON_11YES = (By.CSS_SELECTOR, "#M_inlineRadio21")
#     R_RADIO_BUTTON_11NO = (By.CSS_SELECTOR, "#M_inlineRadio22")
#     R_RADIO_BUTTON_12YES = (By.CSS_SELECTOR, "#M_inlineRadio23")
#     R_RADIO_BUTTON_12NO = (By.CSS_SELECTOR, "#M_inlineRadio24")
#     R_RADIO_BUTTON_13YES = (By.CSS_SELECTOR, "#M_inlineRadio25")
#     R_RADIO_BUTTON_13NO = (By.CSS_SELECTOR, "#M_inlineRadio26")
#     R_RADIO_BUTTON_14YES = (By.CSS_SELECTOR, "#M_inlineRadio27")
#     R_RADIO_BUTTON_14NO = (By.CSS_SELECTOR, "#M_inlineRadio28")
#     R_RADIO_BUTTON_SUBRECIPIENT = (By.CSS_SELECTOR, "#M_inlineRadio29")
#     R_RADIO_BUTTON_CONTRACTOR = (By.CSS_SELECTOR, "#M_inlineRadio30")
#     R_JUSTIFICATION_FIELD = (By.ID, "txtuseofjudgement")
#     R_SAVE_2_BUTTON = (By.CSS_SELECTOR, "#btnSave")
#     R_BACK_2_BUTTON = (By.CSS_SELECTOR, "#btnClear")
#     R_PROPOSED_SUBAWARD_AMOUNT = (By.CSS_SELECTOR, "#M_txtsubawardamount")
#     R_PROPOSED_SUBAWARD_TITLE = (By.CSS_SELECTOR, "#M_txtsubawardtitle")
#     R_SUBRECIPIENT_EMAIL = (By.CSS_SELECTOR, "#M_txtsubrecipientemail")
#     R_PROPOSED_SUBAWARD_TYPE = (By.CSS_SELECTOR, "#M_drpsubawardtype")
#     R_FSQ_RB_GRM = (By.ID, "option1")
#     R_FSQ_RB_HR = (By.ID, "option2")
#     R_FSQ_RB_AF = (By.ID, "option3")
#     R_FSQ_RB_AD = (By.ID, "option4")
#     R_FSQ_RB_PST = (By.ID, "option5")
#     R_FSQ_RB_CEB = (By.ID, "option6")
#     R_PREPARED_BY_NAME = (By.ID, "M_txtpreparedsignature")
#     R_PREPARED_BY_DATE = (By.ID, "M_txtprepareddate")
#
#     def get_subaward_code_reviewer(self):
#         subaward_code_field = WebDriverWait(self.driver, 10).until(
#             EC.presence_of_element_located(self.SUBAWARD_CODE_LOCATOR))
#         return subaward_code_field.text.strip()
#
#     def click_on_review_needed(self):
#         try:
#             review_needed_action = WebDriverWait(self.driver, 10).until(
#                 EC.element_to_be_clickable(self.REVIEW_NEEDED_FIELD))
#             reviewer_code = self.get_subaward_code_reviewer()
#             pm_code = self.get_subaward_code_pm()
#             if reviewer_code == pm_code:
#                 review_needed_action.click()
#                 WebDriverWait(self.driver, 10).until(
#                     EC.presence_of_element_located((By.CSS_SELECTOR, ".tittle_heading")))
#             else:
#                 print(f"Subaward code mismatch: Reviewer({reviewer_code}) ≠ PM({pm_code})")
#         except Exception as e:
#             print(f"Error in click_on_review_needed: {e}")
#
#     def get_selected_fsq(self):
#         try:
#             subaward_amount = self.driver.find_element(*self.R_PROPOSED_SUBAWARD_AMOUNT)
#             subaward_type = self.driver.find_element(*self.R_PROPOSED_SUBAWARD_TYPE)
#
#             amount = float(subaward_amount.get_attribute("value").replace(",", "").strip() or 0)
#             sub_type = subaward_type.get_attribute("value").strip().lower()
#             selected_radios = []
#
#             if amount > 25000 and sub_type == "cost reimbursement":
#                 for locator, label in [
#                     (self.R_FSQ_RB_GRM, "GRM"),
#                     (self.R_FSQ_RB_HR, "HR"),
#                     (self.R_FSQ_RB_AF, "AF"),
#                     (self.R_FSQ_RB_AD, "AD"),
#                     (self.R_FSQ_RB_CEB, "CEB")
#                 ]:
#                     if self.driver.find_element(*locator).is_selected():
#                         selected_radios.append(label)
#
#             elif amount > 25000 and sub_type == "fixed amount":
#                 for locator, label in [
#                     (self.R_FSQ_RB_GRM, "GRM"),
#                     (self.R_FSQ_RB_CEB, "CEB")
#                 ]:
#                     if self.driver.find_element(*locator).is_selected():
#                         selected_radios.append(label)
#
#             else:
#                 for locator, label in [
#                     (self.R_FSQ_RB_GRM, "GRM"),
#                     (self.R_FSQ_RB_CEB, "CEB")
#                 ]:
#                     if self.driver.find_element(*locator).is_selected():
#                         selected_radios.append(label)
#
#             return ", ".join(selected_radios)
#         except Exception as e:
#             print(f"Error in get_selected_fsq: {e}")
#             return "Error"
#
#     def get_reviewer_page_data(self):
#
#         def is_radio_selected(locator):
#             return self.driver.find_element(*locator).is_selected()
#
#         def get_selected_radio(yes_locator, no_locator):
#             if is_radio_selected(yes_locator):
#                 return "Yes"
#             elif is_radio_selected(no_locator):
#                 return "No"
#             return "Not Selected"
#
#         def get_selected_type(locator1, locator2):
#             if is_radio_selected(locator1):
#                 return "Subrecipient"
#             elif is_radio_selected(locator2):
#                 return "Contractor"
#             return "Not Selected"
#
#         return {
#             "Grant Code": self.driver.find_element(*self.R_GRANT_CODE_FIELD).get_attribute("value").strip(),
#             "Fund Code": self.driver.find_element(*self.R_FUND_CODE_FIELD).get_attribute("value").strip(),
#             "Prime Award No": self.driver.find_element(*self.R_PRIME_AWARD_NO_FIELD).get_attribute("value").strip(),
#             "WBS Element": self.driver.find_element(*self.R_WBS_ELEMENT_FIELD).get_attribute("value").strip(),
#             "Reviewer": self.driver.find_element(*self.R_REVIEWER_FIELD).get_attribute("value").strip(),
#             "Grant Name": self.driver.find_element(*self.R_GRANT_NAME_FIELD).get_attribute("value").strip(),
#             "Donor": self.driver.find_element(*self.R_DONOR_FIELD).get_attribute("value").strip(),
#             "Managing Cost Center": self.driver.find_element(*self.R_MANAGING_COST_CENTER_FIELD).text.strip(),
#             "Organization Name": self.driver.find_element(*self.R_ORGANIZATIONS_NAME_FIELD).text.strip(),
#             "Description of Activities": self.driver.find_element(*self.R_DESCRIPTION_OF_ACTIVITIES_FIELD).get_attribute("value").strip(),
#             "Justification": self.driver.find_element(*self.R_JUSTIFICATION_FIELD).get_attribute("value").strip(),
#             "Proposed Subaward Amount": self.driver.find_element(*self.R_PROPOSED_SUBAWARD_AMOUNT).get_attribute("value").strip(),
#             "Proposed Subaward Title": self.driver.find_element(*self.R_PROPOSED_SUBAWARD_TITLE).get_attribute("value").strip(),
#             "Subrecipient Email": self.driver.find_element(*self.R_SUBRECIPIENT_EMAIL).get_attribute("value").strip(),
#             "Proposed Subaward Type": self.driver.find_element(*self.R_PROPOSED_SUBAWARD_TYPE).get_attribute("value").strip(),
#             "Prepared By Name": self.driver.find_element(*self.R_PREPARED_BY_NAME).get_attribute("value").strip(),
#             "Prepared By Date": self.driver.find_element(*self.R_PREPARED_BY_DATE).get_attribute("value").strip(),
#             "FCDO Applicable": get_selected_radio(self.R_FCDO_RADIO_YES, self.R_FCDO_RADIO_NO),
#             **{
#                 f"Radio {i}": get_selected_radio(
#                     getattr(self, f"R_RADIO_BUTTON_{i}YES"),
#                     getattr(self, f"R_RADIO_BUTTON_{i}NO")
#                 ) for i in range(1, 15)
#             },
#             "Subrecipient or Contractor": get_selected_type(self.R_RADIO_BUTTON_SUBRECIPIENT, self.R_RADIO_BUTTON_CONTRACTOR),
#             "Functional Support Questionnaire": self.get_selected_fsq()
#         }
#
#
