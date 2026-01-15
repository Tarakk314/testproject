import csv
import os
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
from Pages.login_page import LoginPage



class ProcessManagerPage(LoginPage):
    NEW_SUBAWARD_BUTTON = (By.CSS_SELECTOR, ".btn.btn-hover.btn-active")
    GRANT_CODE_FIELD = (By.NAME,"GrantCode")
    FUND_CODE_FIELD = (By.NAME,"FundCode")
    PRIME_AWARD_NO_FIELD = (By.NAME,"PrimeAwardNumber")
    WBS_ELEMENT_FIELD = (By.NAME,"WBSElement")
    REVIEWER_FIELD = (By.NAME,"ReviewerId")
    GRANT_NAME_FIELD = (By.NAME,"GrantName")
    DONOR_FIELD = (By.NAME,"Donor")
    MANAGING_COST_CENTER_FIELD = (By.ID,"select2-M_drpcostcenter-container")
    MCC_SUB_FIELD = (By.XPATH, "//input[@aria-label='Search']")
    ORGANIZATIONS_NAME_FIELD = (By.ID,"select2-M_drporganization-container")
    ORN_SUB_FIELD = (By.CSS_SELECTOR,"input[aria-label='Search']")
    FCDO_RADIO_YES = (By.CSS_SELECTOR,"#M_radioFCDOYes")
    FCDO_RADIO_NO = (By.CSS_SELECTOR, "#M_radioFCDONo")

    SAVE_BUTTON = (By.ID,"btnSave")
    BACK_BUTTON = (By.ID,"btnClear")

    DELEGATION_MEMBER_YES = (By.ID,"M_DelegationStep2Radio1")
    DELEGATION_MEMBER_NO = (By.ID,"M_DelegationStep2Radio2")
    DESCRIPTION_OF_ACTIVITIES_FIELD = (By.CSS_SELECTOR, "#M_txtdescription")
    RADIO_BUTTON_1YES = (By.CSS_SELECTOR,"#M_inlineRadio1")
    RADIO_BUTTON_1NO = (By.CSS_SELECTOR, "#M_inlineRadio2")
    RADIO_BUTTON_2YES = (By.CSS_SELECTOR,"#M_inlineRadio3")
    RADIO_BUTTON_2NO = (By.CSS_SELECTOR, "#M_inlineRadio4")
    RADIO_BUTTON_3YES = (By.CSS_SELECTOR,"#M_inlineRadio5")
    RADIO_BUTTON_3NO = (By.CSS_SELECTOR, "#M_inlineRadio6")
    RADIO_BUTTON_4YES = (By.CSS_SELECTOR,"#M_inlineRadio7")
    RADIO_BUTTON_4NO = (By.CSS_SELECTOR, "#M_inlineRadio8")
    RADIO_BUTTON_5YES = (By.CSS_SELECTOR,"#M_inlineRadio9")
    RADIO_BUTTON_5NO = (By.CSS_SELECTOR, "#M_inlineRadio10")
    RADIO_BUTTON_6YES = (By.CSS_SELECTOR,"#M_inlineRadio11")
    RADIO_BUTTON_6NO = (By.CSS_SELECTOR, "#M_inlineRadio12")
    RADIO_BUTTON_7YES = (By.CSS_SELECTOR,"#M_inlineRadio13")
    RADIO_BUTTON_7NO = (By.CSS_SELECTOR, "#M_inlineRadio14")
    RADIO_BUTTON_8YES = (By.CSS_SELECTOR,"#M_inlineRadio15")
    RADIO_BUTTON_8NO = (By.CSS_SELECTOR, "#M_inlineRadio16")
    RADIO_BUTTON_9YES = (By.CSS_SELECTOR,"#M_inlineRadio17")
    RADIO_BUTTON_9NO = (By.CSS_SELECTOR, "#M_inlineRadio18")
    RADIO_BUTTON_10YES = (By.CSS_SELECTOR,"#M_inlineRadio19")
    RADIO_BUTTON_10NO = (By.CSS_SELECTOR, "#M_inlineRadio20")
    RADIO_BUTTON_11YES = (By.CSS_SELECTOR,"#M_inlineRadio21")
    RADIO_BUTTON_11NO = (By.CSS_SELECTOR, "#M_inlineRadio22")
    RADIO_BUTTON_12YES = (By.CSS_SELECTOR,"#M_inlineRadio23")
    RADIO_BUTTON_12NO = (By.CSS_SELECTOR, "#M_inlineRadio24")
    RADIO_BUTTON_13YES = (By.CSS_SELECTOR,"#M_inlineRadio25")
    RADIO_BUTTON_13NO = (By.CSS_SELECTOR, "#M_inlineRadio26")
    RADIO_BUTTON_14YES = (By.CSS_SELECTOR,"#M_inlineRadio27")
    RADIO_BUTTON_14NO = (By.CSS_SELECTOR, "#M_inlineRadio28")
    RADIO_BUTTON_SUBRECIPIENT = (By.CSS_SELECTOR,"#M_inlineRadio29")
    RADIO_BUTTON_CONTRACTOR = (By.CSS_SELECTOR,"#M_inlineRadio30")
    JUSTIFICATION_FIELD = (By.ID,"txtuseofjudgement")
    SAVE_2_BUTTON  = (By.CSS_SELECTOR,"#btnSave")
    BACK_2_BUTTON = (By.CSS_SELECTOR,"#btnClear")
    PROPOSED_SUBAWARD_AMOUNT = (By.CSS_SELECTOR,"#M_txtsubawardamount")
    PROPOSED_SUBAWARD_TITLE = (By.CSS_SELECTOR,"#M_txtsubawardtitle")
    SUBRECIPIENT_EMAIL =  (By.CSS_SELECTOR,"#M_txtsubrecipientemail")
    PROPOSED_SUBAWARD_TYPE = (By.CSS_SELECTOR,"#M_drpsubawardtype")
    FSQ_RB_GRM = (By.ID,"option1")
    FSQ_RB_HR = (By.ID,"option2")
    FSQ_RB_AF = (By.ID,"option3")
    FSQ_RB_AD = (By.ID, "option4")
    FSQ_RB_PST = (By.ID, "option5")
    FSQ_RB_CEB = (By.ID, "option6")
    PREPARED_BY_NAME = (By.ID,"M_txtpreparedsignature")
    PREPARED_BY_DATE = (By.ID,"M_txtprepareddate")
    ACCOUNT_HOLDER_NAME = (By.CSS_SELECTOR,"span[class='wcs_font-weight']")
    SUBMIT_BUTTON = (By.ID,"btnSave")
    SUBAWARD_CODE_LOCATOR = (By.XPATH, "//tbody/tr[1]/td[1]")





    def click_on_create_new_subaward(self):
        new_subaward_button = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(self.NEW_SUBAWARD_BUTTON)
            )
        new_subaward_button.click()

    def enter_grant_code(self,grant_code):
        grant_code_field = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(self.GRANT_CODE_FIELD))
        grant_code_field.clear()
        grant_code_field.send_keys(grant_code)
        time.sleep(1)
        grant_code_field.send_keys(Keys.ARROW_DOWN)
        grant_code_field.send_keys(Keys.ENTER)

    # def verify_fund_code(self,fund_code):
    #     fund_code_field =WebDriverWait(self.driver,5).until(EC.visibility_of_element_located(self.FUND_CODE_FIELD))
    #     actual_fund_code = fund_code_field.get_attribute("value")
    #     if actual_fund_code == fund_code:
    #         fund_code_field.send_keys(fund_code)

    # def verify_prime_award_no(self,prime_award_no):
    #     prime_award_no_field = WebDriverWait(self.driver,5).until(EC.visibility_of_element_located(self.PRIME_AWARD_NO_FIELD))
    #     actual_prime_award_no = prime_award_no_field.get_attribute("value")
    #     assert actual_prime_award_no == prime_award_no, f"Mismatch: Expected'{prime_award_no}', Found'{actual_prime_award_no}'"
    #     print(f"Fund Code Verified: '{actual_prime_award_no}'")
    def enter_wbs_element(self,wbs_element):
        wbs_element_field = self.wait_for_element(*self.WBS_ELEMENT_FIELD)
        wbs_element_field.send_keys(wbs_element)
        time.sleep(1)
        wbs_element_field.send_keys(Keys.ARROW_DOWN)
        wbs_element_field.send_keys(Keys.ENTER)

    def select_reviewer(self,reviewer):
        reviewer_dropdown = self.wait_for_element(*self.REVIEWER_FIELD)
        reviewer_dropdown.click()
        time.sleep(1)
        if reviewer:
            try:
              Select(reviewer_dropdown).select_by_visible_text(reviewer)

            except Exception as e:
                print(f" Error selecting reviewer: {e}")
    # def verify_grant_name(self,grant_name):
    #     grant_name_dropdown = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.GRANT_NAME_FIELD))
    #     if grant_name:
    #         try:
    #             actual_grant_name = grant_name_dropdown.get_attribute("value")
    #             assert actual_grant_name == grant_name, f"Mismatch: Expected'{grant_name}', Found'{actual_grant_name}'"
    #         except:
    #             grant_name_dropdown.clear()
    #             grant_name_dropdown.send_keys(grant_name)
    #             grant_name_dropdown.send_keys(Keys.ARROW_DOWN)
    #             grant_name_dropdown.send_keys(Keys.ENTER)
    # def verify_donor(self,donor):
    #     donor_dropdown = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.DONOR_FIELD))
    #     if donor:
    #         try:
    #             actual_donor = donor_dropdown.get_attribute("value")
    #             assert actual_donor == donor,f"Mismatch: Expected'{donor}', Found'{actual_donor}'"
    #         except:
    #             donor_dropdown.clear()
    #             donor_dropdown.send_keys(donor)
    #             donor_dropdown.send_keys(Keys.ARROW_DOWN)
    #             donor_dropdown.send_keys(Keys.ENTER)
    # def verify_managing_cost_center(self,managing_cost_center):
    #     managing_cost_center_dropdown = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.MANAGING_COST_CENTER_FIELD))
    #     if managing_cost_center:
    #         try:
    #             actual_managing_cost_center = managing_cost_center_dropdown.get_attribute("value")
    #             assert actual_managing_cost_center == managing_cost_center, f"Mismatch: Expected '{managing_cost_center}, Found'{actual_managing_cost_center}'"
    #         except:
    #             managing_cost_center_dropdown.click()
    #             enter_mcc_field = self.wait_for_element(self.MCC_SUB_FIELD)
    #             enter_mcc_field.send_keys(managing_cost_center)
    #             enter_mcc_field.send_keys(Keys.ARROW_DOWN)
    #             enter_mcc_field.send_keys(Keys.ENTER)



    def select_organizations_name(self,organization_name):
        organization_name_field = self.wait_for_element(*self.ORGANIZATIONS_NAME_FIELD)
        organization_name_field.click()
        enter_orn_field = self.wait_for_element(*self.ORN_SUB_FIELD)
        enter_orn_field.clear()
        enter_orn_field.send_keys(organization_name)
        time.sleep(1)
        enter_orn_field.send_keys(Keys.ARROW_DOWN)
        enter_orn_field.send_keys(Keys.ENTER)

    def select_fcdo(self,fcdo):
        fcdo_radio_button_yes = self.wait_for_element(*self.FCDO_RADIO_YES)
        fcdo_radio_button_no = self.wait_for_element(*self.FCDO_RADIO_NO)

        if fcdo == "yes":
            fcdo_radio_button_yes.click()
        else:
            fcdo_radio_button_no.click()
        time.sleep(1)




    def scroll_down_page(self, pixels=1000):
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")

    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def click_save(self, timeout=5):
            save_button = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((By.ID, "btnSave"))
            )
            save_button.click()
        # # self.scroll_to_element(self.SAVE_BUTTON)
        #
        # save = self.wait_for_element(*self.SAVE_BUTTON)
        # # self.driver.execute_script("arguments[0].click();", save)
        # save.click()
    def select_delegation_member(self,delegation):
        delegation_yes = self.wait_for_element(*self.DELEGATION_MEMBER_YES)
        delegation_no = self.wait_for_element(*self.DELEGATION_MEMBER_NO)
        if delegation

    def enter_description(self,description):
        description_field = self.wait_for_element(*self.DESCRIPTION_OF_ACTIVITIES_FIELD)
        description_field.clear()
        description_field.send_keys(description)
        time.sleep(2)
    # SECTION - 1(Subrecipient)
    def select_statement1(self,selection1):
        radio_button_1yes = self.wait_for_element(*self.RADIO_BUTTON_1YES)
        radio_button_1no = self.wait_for_element(*self.RADIO_BUTTON_1NO)
        if selection1 == "yes":
            radio_button_1yes.click()
        else:
            radio_button_1no.click()
        time.sleep(1)

    def select_statement2(self,selection2):
        radio_button_2yes = self.wait_for_element(*self.RADIO_BUTTON_2YES)
        radio_button_2no = self.wait_for_element(*self.RADIO_BUTTON_2NO)

        if selection2 == "yes":
            radio_button_2yes.click()
        else:
            radio_button_2no.click()
        time.sleep(1)

    def select_statement3(self,selection3):
        radio_button_3yes = self.wait_for_element(*self.RADIO_BUTTON_3YES)
        radio_button_3no = self.wait_for_element(*self.RADIO_BUTTON_3NO)
        if selection3 == "yes":
           radio_button_3yes.click()
        else:
            radio_button_3no.click()
        time.sleep(1)
    def select_statement4(self,selection4):
        radio_button_4yes = self.wait_for_element(*self.RADIO_BUTTON_4YES)
        radio_button_4no = self.wait_for_element(*self.RADIO_BUTTON_4NO)
        if selection4 == "yes":
           radio_button_4yes.click()
        else:
            radio_button_4no.click()
        time.sleep(1)
    def select_statement5(self,selection5):
        radio_button_5yes = self.wait_for_element(*self.RADIO_BUTTON_5YES)
        radio_button_5no = self.wait_for_element(*self.RADIO_BUTTON_5NO)
        if selection5 == "yes":
           radio_button_5yes.click()
        else:
            radio_button_5no.click()
        time.sleep(1)

    def select_statement6(self,selection6):
        radio_button_6yes = self.wait_for_element(*self.RADIO_BUTTON_6YES)
        radio_button_6no = self.wait_for_element(*self.RADIO_BUTTON_6NO)
        if selection6 == "yes":
           radio_button_6yes.click()
        else:
            radio_button_6no.click()
        time.sleep(1)
    def select_statement7(self,selection7):
        radio_button_7yes = self.wait_for_element(*self.RADIO_BUTTON_7YES)
        radio_button_7no = self.wait_for_element(*self.RADIO_BUTTON_7NO)
        if selection7 == "yes":
           radio_button_7yes.click()
        else:
            radio_button_7no.click()
        time.sleep(1)
    def select_statement8(self,selection8):
        radio_button_8yes = self.wait_for_element(*self.RADIO_BUTTON_8YES)
        radio_button_8no = self.wait_for_element(*self.RADIO_BUTTON_8NO)
        if selection8 == "yes":
           radio_button_8yes.click()
        else:
            radio_button_8no.click()
        time.sleep(1)
    def select_statement9(self,selection9):
        radio_button_9yes = self.wait_for_element(*self.RADIO_BUTTON_9YES)
        radio_button_9no = self.wait_for_element(*self.RADIO_BUTTON_9NO)
        if selection9 == "yes":
           radio_button_9yes.click()
        else:
            radio_button_9no.click()
        time.sleep(1)
    def select_statement10(self,selection10):
        radio_button_10yes = self.wait_for_element(*self.RADIO_BUTTON_10YES)
        radio_button_10no = self.wait_for_element(*self.RADIO_BUTTON_10NO)
        if selection10 == "yes":
           radio_button_10yes.click()
        else:
            radio_button_10no.click()
        time.sleep(1)
    def select_statement11(self,selection11):
        radio_button_11yes = self.wait_for_element(*self.RADIO_BUTTON_11YES)
        radio_button_11no = self.wait_for_element(*self.RADIO_BUTTON_11NO)
        if selection11 == "yes":
           radio_button_11yes.click()
        else:
            radio_button_11no.click()

        time.sleep(1)
    def select_statement12(self,selection12):
        radio_button_12yes = self.wait_for_element(*self.RADIO_BUTTON_12YES)
        radio_button_12no = self.wait_for_element(*self.RADIO_BUTTON_12NO)
        if selection12 == "yes":
           radio_button_12yes.click()
        else:
            radio_button_12no.click()
        time.sleep(1)
    def select_statement13(self,selection13):
        radio_button_13yes = self.wait_for_element(*self.RADIO_BUTTON_13YES)
        radio_button_13no = self.wait_for_element(*self.RADIO_BUTTON_13NO)
        if selection13 == "yes":
           radio_button_13yes.click()
        else:
            radio_button_13no.click()
        time.sleep(1)
    def select_statement14(self,selection14):
        radio_button_14yes = self.wait_for_element(*self.RADIO_BUTTON_14YES)
        radio_button_14no = self.wait_for_element(*self.RADIO_BUTTON_14NO)
        if selection14 == "yes":
           radio_button_14yes.click()
        else:
            radio_button_14no.click()

    def select_determination (self,determination):
        radio_button_subrecipient = self.wait_for_element(*self.RADIO_BUTTON_SUBRECIPIENT)
        radio_button_contractor = self.wait_for_element(*self.RADIO_BUTTON_CONTRACTOR)
        if determination == "Subrecipient":
            radio_button_subrecipient.click()
        elif determination == "Contractor":
            radio_button_contractor.click()
        else:
            raise ValueError(f"Invalid determination value: '{determination}'. Expected 'Subrecipient' or 'Contractor'.")

    def enter_justification(self, justification):
        justification_field = self.wait_for_element(*self.JUSTIFICATION_FIELD)
        justification_field.clear()
        justification_field.send_keys(justification)
        time.sleep(2)

    def click_on_save(self,timeout = 10):

        save_button = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((By.ID, "btnSave"))
        )
        save_button.click()

        # # self.scroll_to_element(self.SAVE_2_BUTTON)
        # save = self.element_to_click(*self.SAVE_2_BUTTON)
        # time.sleep(2)
        # # self.driver.execute_script("arguments[0].click();", save)
        # save.click()
    def enter_proposed_subaward_amount(self,ps_amount):
        subaward_amount_field = self.wait_for_element(*self.PROPOSED_SUBAWARD_AMOUNT)
        subaward_amount_field.clear()
        subaward_amount_field.send_keys(ps_amount)
        time.sleep(2)
    def enter_proposed_subaward_title(self,ps_title):
        subaward_title_field = self.wait_for_element(*self.PROPOSED_SUBAWARD_TITLE)
        subaward_title_field.clear()
        subaward_title_field.send_keys(ps_title)
        time.sleep(1)
    def enter_subrecipient_email(self,subrecipient_email,output_file="subrecipient_output.txt"):
        subrecipient_email_field = self.wait_for_element(*self.SUBRECIPIENT_EMAIL)
        existing_value = subrecipient_email_field.get_attribute("value").strip()
        if existing_value:
            message = f"Existing subrecipient email found: {existing_value}"
            print(message)
            return existing_value
        else:
            subrecipient_email_field.clear()
            subrecipient_email_field.send_keys(subrecipient_email)
            return None

    def select_subaward_type(self,ps_type):
        subaward_type_dropdown = self.wait_for_element(*self.PROPOSED_SUBAWARD_TYPE)
        subaward_type_dropdown.click()
        time.sleep(1)
        if ps_type:
            try:
                Select(subaward_type_dropdown).select_by_visible_text(ps_type)
            except Exception as e:
                print(f" Error selecting reviewer: {e}")
    def get_prepared_name(self):
        return self.driver.find_element(*self.PREPARED_BY_NAME).get_attribute("value")

    def get_account_holder_name(self):
        return self.driver.find_element(*self.ACCOUNT_HOLDER_NAME).text

    def get_prepared_date(self):
        return self.driver.find_element(*self.PREPARED_BY_DATE).get_attribute("value")


    def validate_name_and_date(self):
        prepared_name = self.get_prepared_name()
        # print(f"prepared name is {prepared_name}")
        account_holder_name = self.get_account_holder_name()
        # print(f"account holder name is {account_holder_name}")
        cleaned_prepared_name = prepared_name.strip().lower()
        cleaned_account_holder_name = account_holder_name.replace("|", "").strip().lower()

        # print(f"prepared actual name is {cleaned_prepared_name}")
        # print(f"account holder name is {cleaned_account_holder_name}")
        assert cleaned_prepared_name.strip().lower() == cleaned_account_holder_name.strip().lower(),\
            f"prepared name'{cleaned_prepared_name}' and Account holder name '{cleaned_account_holder_name}' do not match!"

        prepared_date = self.get_prepared_date()
        today = datetime.today().strftime("%m/%d/%Y")
        assert prepared_date.strip() == today,\
            f"prepared time '{prepared_date}' does not match today's date '{today}'!"
        # print(f"[VALIDATION PASSED] Name and date matched {prepared_name},{prepared_date}")

    def click_submit_button(self):
        submit_button = self.wait_for_element(*self.SUBMIT_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView(true);",submit_button)
        time.sleep(1)
        submit_button.click()
        time.sleep(5)

    def get_subaward_code_pm(self):
        try:
            subaward_code_element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.SUBAWARD_CODE_LOCATOR)
            )
            subaward_code = subaward_code_element.text.strip()
            print(f"Subaward Code : {subaward_code}")
            return subaward_code

        except Exception as e:
            print(f"Error retrieving subaward code: {e}")
            return None













