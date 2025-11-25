# tests/test_facility_registration.py

import allure
from utils.data_generator import generate_facility_data
from utils.excel_util import save_facility_data_to_excel

from pages.landing_page import LandingPage
from pages.facility_login_page import FacilityLoginPage
from pages.otp_page import OtpPage
from pages.facility_list_page import FacilityListPage
from pages.facility_registration_page import FacilityRegistrationPage
from pages.facility_success_modal import FacilitySuccessModalPage

from utils.config import BASE_URL, SUPERADMIN_USERNAME, SUPERADMIN_PASSWORD, DEFAULT_OTP


@allure.feature("Facility Registration")
@allure.story("Positive Flow - Complete Facility Creation")
def test_facility_registration_positive(page):

    # ==========================================================
    #   STEP 0 → Navigate to application
    # ==========================================================
    page.goto(BASE_URL)

    # ==========================================================
    # STEP 1 → Landing Page → Facility Login
    # ==========================================================
    landing = LandingPage(page)
    landing.click_facility_login()

    # ==========================================================
    # STEP 2 → Login with SuperAdmin
    # ==========================================================
    login = FacilityLoginPage(page)
    login.login(SUPERADMIN_USERNAME, SUPERADMIN_PASSWORD)

    # ==========================================================
    # STEP 3 → OTP Page
    # ==========================================================
    otp = OtpPage(page)
    otp.submit_otp(DEFAULT_OTP)

    # ==========================================================
    # STEP 4 → Facility List Page → Click Add Facility
    # ==========================================================
    facility_list = FacilityListPage(page)
    facility_list.click_add_facility()

    # ==========================================================
    # STEP 5 → Facility Registration Form
    # ==========================================================
    data = generate_facility_data()

    facility = FacilityRegistrationPage(page)

    # ─── TAB 1: Basic Info ─────────────────────────────────────
    facility.fill_basic_info(data)

    # ─── TAB 2: Tier Info ──────────────────────────────────────
    facility.fill_tier_info(data)

    # ─── TAB 3: License & Upload ───────────────────────────────
    facility.fill_license_and_upload(data)

    # ─── TAB 4: Location Info ───────────────────────────────────
    facility.fill_location_info(data)

    # ==========================================================
    # STEP 6 → Success Modal
    # ==========================================================
    # SUCCESS MODAL
    success = FacilitySuccessModalPage(page)
    success.verify_success()
    success.click_create_admin()

    # ==========================================================
    # STEP 7 → Save to Excel
    # ==========================================================
    save_facility_data_to_excel(data)
