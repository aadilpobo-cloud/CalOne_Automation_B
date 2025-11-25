# pages/facility_list_page.py

import allure
from pages.base_page import BasePage
from locators.facility_list_locators import FacilityListLocators as L


class FacilityListPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.add_facility_btn = page.get_by_role(**L.ADD_FACILITY_BTN)

    @allure.step("Click on 'Add Facility' button to open Facility Registration Form")
    def click_add_facility(self):
        """Navigates to the Facility Registration form page."""
        self.wait_and_click(self.add_facility_btn)
        self.screenshot_attach("Navigated to Facility Registration Form")
