from pages.base_page import BasePage
from locators.otp_locators import OtpLocators as L
import allure

class OtpPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.otp_input = page.get_by_role(**L.OTP_INPUT)
        self.verify_btn = page.get_by_role(**L.VERIFY_OTP_BTN)

    @allure.step("Submit OTP")
    def submit_otp(self, otp):
        self.otp_input.click()
        self.otp_input.fill(otp)
        self.click(self.verify_btn)
