from pages.base_page import BasePage
from locators.facility_admin_locators import *
import allure
import time

class FacilityAdminPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        # Basic Details
        self.upload_icon = page.locator(UPLOAD_ICON[0])
        self.facility_dropdown = page.get_by_role(*FACILITY_DROPDOWN)
        self.prefix_dropdown = page.get_by_role(*PREFIX_DROPDOWN)
        self.fullname_field = page.get_by_role(*FULLNAME_FIELD)
        self.suffix_dropdown = page.get_by_role(*SUFFIX_DROPDOWN)
        self.empid_field = page.get_by_role(*EMPID_FIELD)
        self.phone_field = page.get_by_role(*PHONE_FIELD)
        self.gender_dropdown = page.get_by_role(*GENDER_DROPDOWN)
        self.language_dropdown = page.get_by_role(*LANGUAGE_DROPDOWN)
        self.next_btn = page.get_by_role(*NEXT_BTN)

        # Role Info
        self.role_dropdown = page.get_by_role(*ROLE_DROPDOWN)
        self.primary_location = page.get_by_role(*PRIMARY_LOCATION)
        self.secondary_location = page.get_by_role(*SECONDARY_LOCATION)

        # Account Info
        self.username_field = page.get_by_role(*USERNAME_FIELD)
        self.email_field = page.get_by_role(*EMAIL_FIELD)
        self.create_btn = page.get_by_role(*CREATE_BTN)

    @allure.step("Fill Basic Details")
    def fill_basic_details(self, data, facility_name):
        self.upload_icon.click()

        self.page.locator("body").set_input_files(data["profile_image"])

        self.facility_dropdown.click()
        self.page.get_by_role("option", name=facility_name).click()

        self.prefix_dropdown.click()
        self.page.get_by_role("option", name=data["prefix"]).click()

        self.fill(self.fullname_field, data["full_name"])

        self.suffix_dropdown.click()
        self.page.get_by_role("option", name=data["suffix"]).click()

        self.fill(self.empid_field, data["employee_id"])
        self.fill(self.phone_field, data["phone"])

        self.gender_dropdown.click()
        self.page.get_by_role("option", name=data["gender"]).click()

        self.language_dropdown.click()
        for lang in data["languages"]:
            self.page.get_by_role("option", name=lang).click()

        self.screenshot_attach("Step 1 - Basic Details")
        self.click(self.next_btn)

    @allure.step("Fill Role and Location")
    def fill_role_and_location(self, data, facility_name):
        self.role_dropdown.click()
        self.page.get_by_role("option", name=data["role"]).click()

        self.primary_location.click()
        self.page.get_by_role("option", name=facility_name).click()

        self.secondary_location.click()
        self.page.get_by_role("option", name=data["secondary_location"]).click()

        self.screenshot_attach("Step 2 - Role & Location")
        self.click(self.next_btn)
        time.sleep(1)

    @allure.step("Fill Account Info")
    def fill_account_details(self, data):
        self.fill(self.username_field, data["username"])
        self.fill(self.email_field, data["email"])

        self.screenshot_attach("Step 3 - Account Info")
        self.click(self.create_btn)

        time.sleep(2)
