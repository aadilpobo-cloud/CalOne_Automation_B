from pages.base_page import BasePage
from locators.login_locators import LoginLocators as L
import allure

class FacilityLoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.username = page.get_by_role(**L.USERNAME)
        self.password = page.get_by_role(**L.PASSWORD)
        self.signin_btn = page.get_by_role(**L.SIGNIN_BTN)

    @allure.step("Login with username & password")
    def login(self, username, password):
        self.fill(self.username, username)
        self.fill(self.password, password)
        self.click(self.signin_btn)

        # Wait for OTP page
        self.page.wait_for_url("**/auth/user-otp*")
