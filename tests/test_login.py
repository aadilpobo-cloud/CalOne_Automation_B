from pages.landing_page import LandingPage
from pages.facility_login_page import FacilityLoginPage
from pages.otp_page import OtpPage
from utils.config import BASE_URL, SUPERADMIN_USERNAME, SUPERADMIN_PASSWORD, DEFAULT_OTP
import allure

@allure.feature("Login Module")
def test_login_success(page):

    # Step 1: Navigate
    page.goto(BASE_URL)

    # Step 2: Landing Page → Facility Login
    landing = LandingPage(page)
    landing.click_facility_login()

    # Step 3: Facility Login
    login = FacilityLoginPage(page)
    login.login(SUPERADMIN_USERNAME, SUPERADMIN_PASSWORD)

    # Step 4: OTP Page
    otp = OtpPage(page)
    otp.submit_otp(DEFAULT_OTP)

    # Step 5: Validate login success
    # Wait until URL changes from OTP page (up to 20 seconds)
    page.wait_for_function(
        """() => !window.location.href.includes('user-otp')""",
        timeout=20000
    )

    # Give additional buffer (UI load)
    page.wait_for_load_state("networkidle")

    print("Final URL after OTP:", page.url)

