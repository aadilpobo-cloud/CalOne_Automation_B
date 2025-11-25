# pages/landing_page.py

from pages.base_page import BasePage
from locators.landing_locators import LandingLocators as L
import allure

class LandingPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.facility_login_btn = page.get_by_role(**L.FACILITY_LOGIN_BTN)

    @allure.step("Click Facility Login")
    def click_facility_login(self):
        self.click(self.facility_login_btn)
