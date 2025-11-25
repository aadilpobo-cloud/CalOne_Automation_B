# pages/facility_success_modal_page.py

import allure
import time
from pages.base_page import BasePage
from locators.facility_success_modal_locators import FacilitySuccessModalLocators as L


class FacilitySuccessModalPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Wait until success modal text is visible
        self.page.wait_for_selector(f"text={L.SUCCESS_MESSAGE}", timeout=15000)

        # Elements
        self.success_message = page.get_by_text(L.SUCCESS_MESSAGE)
        self.create_admin_btn = page.get_by_role(**L.CREATE_ADMIN_BTN)

    # -------------------------------------------------------------
    @allure.step("Verify Facility Creation Success Modal Appeared")
    def verify_success(self):
        """Ensure the success modal text is visible"""
        self.success_message.wait_for(state="visible", timeout=15000)
        self.screenshot_attach("Success Modal Visible")

    # -------------------------------------------------------------
    @allure.step("Click 'Create Facility Admin'")
    def click_create_admin(self):

        # Ensure modal is visible first
        self.verify_success()

        # Try extracting facility name if shown inside <strong>
        facility_name = "Unknown Facility"
        try:
            strong_ele = self.page.locator("strong").first
            if strong_ele.is_visible():
                facility_name = strong_ele.inner_text().strip()
        except:
            pass

        # PRINT instead of log (BasePage has no log method)
        print(f"Facility Name Detected: {facility_name}")

        # Click the button
        self.wait_and_click(self.create_admin_btn)
        self.screenshot_attach("Clicked Create Facility Admin")

        return facility_name

