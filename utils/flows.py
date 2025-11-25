from utils.config import BASE_URL, SUPERADMIN_USERNAME, SUPERADMIN_PASSWORD, DEFAULT_OTP
from pages.landing_page import LandingPage
from pages.facility_login_page import LoginPage
from pages.otp_page import OtpPage

def superadmin_login(page):
    # 1. Open URL
    page.goto(BASE_URL)

    # 2. Landing → Facility Login
    landing = LandingPage(page)
    landing.open_facility_login()

    # 3. Login page
    login = LoginPage(page)
    login.login(SUPERADMIN_USERNAME, SUPERADMIN_PASSWORD)

    # 4. OTP page
    otp = OtpPage(page)
    otp.submit_otp(DEFAULT_OTP)
