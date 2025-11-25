from pages.base_page import BasePage
from locators.facility_admin_popup_locators import *
import allure
import time
from utils.excel_util import save_admin_data_to_excel
from datetime import datetime

class FacilityAdminPopupPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.open_popup_btn = page.get_by_role(*POPUP_OPEN_BTN)

        self.admin_name = page.get_by_role(*ADMIN_NAME)
        self.admin_email = page.get_by_role(*ADMIN_EMAIL)
        self.admin_phone = page.get_by_role(*ADMIN_PHONE)

        self.mpin = page.get_by_role(*MPIN)
        self.confirm_mpin = page.get_by_role(*CONFIRM_MPIN)

        self.create_btn = page.get_by_role(*CREATE_ADMIN_BTN)

    @allure.step("Open Admin Popup")
    def open_popup(self):
        # Popup may appear automatically
        try:
            if self.admin_name.is_visible(timeout=1000):
                return
        except:
            pass

        # Else click the button
        self.click(self.open_popup_btn)
        self.page.wait_for_selector("text=Admin Name")

    @allure.step("Fill Admin Popup")
    def fill_popup(self, admin_data):
        self.fill(self.admin_name, admin_data["admin_name"])
        self.fill(self.admin_email, admin_data["admin_email"])
        self.fill(self.admin_phone, admin_data["admin_phone"])
        self.fill(self.mpin, admin_data["mpin"])
        self.fill(self.confirm_mpin, admin_data["mpin"])

        self.screenshot_attach("Admin Popup Filled")

    @allure.step("Submit Admin Popup")
    def submit(self, admin_data):
        self.click(self.create_btn)
        time.sleep(2)

        # Save to Excel
        final = admin_data.copy()
        final["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        save_admin_data_to_excel(final)

        allure.attach(str(final), "Saved Admin Popup Data", allure.attachment_type.TEXT)
