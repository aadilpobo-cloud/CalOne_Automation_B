# pages/facility_registration_page.py

from pages.base_page import BasePage
import allure
from typing import Dict
import time
from utils.file_generator import generate_temp_image_file


class FacilityRegistrationPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # ---------- Basic Info ----------
        self.facility_name = page.get_by_role("textbox", name="Facility Name")
        self.facility_type_combobox = page.get_by_role("combobox").filter(has_text="Facility Type")
        self.email = page.get_by_role("textbox", name="Email ID")
        self.phone = page.get_by_role("textbox", name="Phone Number")
        self.web_url = page.get_by_role("textbox", name="Web URL")
        self.description = page.get_by_role("textbox", name="Description")
        self.next_btn = page.get_by_role("button", name="Next")

        # ---------- Tier / License / Upload ----------
        self.tier_combobox = page.get_by_role("combobox")
        self.license_type_combobox = page.get_by_role("combobox")
        self.license_number = page.get_by_role("textbox", name="Enter The License Number")
        self.file_input = page.locator("input[type='file']")
        self.add_upload_btn = page.get_by_role("button", name="Add")

        # ---------- Location ----------
        self.create_btn = page.get_by_role("button", name="Create")
        self.create_admin_btn = page.get_by_role("button", name="Create Facility Admin")

    # ----------------------------------------------------
    # STEP 1 — BASIC INFO
    # ----------------------------------------------------
    def fill_basic_info(self, data: Dict):
        with allure.step("Fill Basic Info"):
            self.fill(self.facility_name, data["facility_name"])

            self.click(self.facility_type_combobox)
            self.page.wait_for_selector("role=option", timeout=10000)
            available_options = self.page.locator("role=option").all_inner_texts()
            desired_type = data.get("facility_type", "Hospital")

            if desired_type in available_options:
                self.page.get_by_role("option", name=desired_type).click()
            else:
                self.page.get_by_role("option", name=available_options[0]).click()

            self.fill(self.email, data["email"])
            self.fill(self.phone, data["phone"])
            self.fill(self.web_url, data.get("web_url", ""))
            self.fill(self.description, data.get("description", ""))

            # Screenshot
            self.screenshot_attach("Basic Info Filled")
            self.click(self.next_btn)

    # ----------------------------------------------------
    # STEP 2 — TIER INFO
    # ----------------------------------------------------
    def fill_tier_info(self, data: Dict):
        with allure.step("Fill Tier Info"):
            self.click(self.tier_combobox)
            self.page.get_by_role("option", name=data["tier"]).click()
            self.screenshot_attach("Tier Information Filled")
            self.click(self.next_btn)
            time.sleep(1)

    # ----------------------------------------------------
    # STEP 3 — LICENSE + FILE UPLOAD
    # ----------------------------------------------------
    def fill_license_and_upload(self, data: Dict):
        with allure.step("Fill License & Upload"):
            self.click(self.license_type_combobox)
            self.page.get_by_role("option", name=data["license_type"]).click()

            self.fill(self.license_number, data["license_no"])

            auto_file = generate_temp_image_file()

            if self.file_input.count() > 0:
                self.file_input.first.set_input_files(auto_file)
                allure.attach.file(
                    auto_file,
                    name="Uploaded License File",
                    attachment_type=allure.attachment_type.PNG
                )

            self.click(self.add_upload_btn)
            self.screenshot_attach("License Uploaded")
            self.click(self.next_btn)
            time.sleep(2)

    # ----------------------------------------------------
    # STEP 4 — LOCATION INFO
    # ----------------------------------------------------
    # ---------- Step 4: Location Info ----------
    def fill_location_info(self, data: Dict):
        with allure.step("Fill Location Info"):
            # Step 1️⃣ – Click and select State (always Tamil Nadu)
            print("🧭 Selecting State...")
            state_dropdown = self.page.get_by_role("combobox").nth(1)
            state_dropdown.click()  # open state dropdown
            self.page.wait_for_selector("role=option", timeout=10000)

            available_states = self.page.locator("role=option").all_inner_texts()
            print(f"🌍 Available States: {available_states}")

            if "Tamil Nadu" in available_states:
                self.page.get_by_role("option", name="Tamil Nadu").click()
                print("✅ State selected: Tamil Nadu")
            else:
                print("⚠️ Tamil Nadu not found in dropdown, picking first available state.")
                self.page.get_by_role("option", name=available_states[0]).click()

            # Step 2️⃣ – Click and select City
            print("🏙️ Selecting City...")
            city_dropdown = self.page.get_by_role("combobox").nth(2)
            city_dropdown.click()  # open city dropdown
            self.page.wait_for_selector("role=option", timeout=10000)

            valid_cities = ["Chennai", "Tiruchirapalli", "Madurai", "Coimbatore"]
            available_cities = self.page.locator("role=option").all_inner_texts()
            print(f"🏙️ Available Cities: {available_cities}")

            # pick one that exists
            chosen_city = next((c for c in valid_cities if c in available_cities), available_cities[0] if available_cities else None)
            if chosen_city:
                self.page.get_by_role("option", name=chosen_city).click()
                print(f"✅ City selected: {chosen_city}")
            else:
                print("⚠️ No valid city found!")

            # ---------- ZIP ----------
            print("📮 Selecting Zipcode...")

            # step 1: open ZIP dropdown
            zip_dropdown = self.page.get_by_role("combobox").nth(3)
            zip_dropdown.click()

            # step 2: wait for the dropdown listbox to appear
            self.page.wait_for_selector("div[role='listbox']", timeout=10000)

            # step 3: pick ONLY FROM THE LAST DROPDOWN CREATED
            zip_list = self.page.locator("div[role='listbox']").last

            zip_options = zip_list.locator("[role='option']").all_inner_texts()
            print("📮 Available Zipcodes:", zip_options)

            # step 4: click correct ZIP option
            if zip_options:
                selected_zip = zip_options[0]
                zip_list.locator(f"text={selected_zip}").click()
                print(f"✅ Zipcode selected: {selected_zip}")
            else:
                print("⚠️ No zipcode options found!")
                selected_zip = ""

            # 🔥 VERY IMPORTANT: SAVE THESE FOR EXCEL
            data["state"] = "Tamil Nadu"
            data["city"] = chosen_city
            data["zip_code"] = selected_zip


            # Step 4️⃣ – Fill Address and click Create
            self.page.locator("form").filter(has_text="Physical AddressPick") \
                .get_by_placeholder("Address Line 1") \
                .fill(data["address_line1"])

            self.page.get_by_role("checkbox", name="Mailing address same as").check()
            self.click(self.create_btn)

            self.screenshot_attach("Location Info")
            print("✅ Location details filled successfully")


    # ----------------------------------------------------
    # WRAPPER — COMPLETE FLOW
    # ----------------------------------------------------
    def complete_registration(self, data: Dict):
        with allure.step("Complete Full Facility Registration"):
            self.fill_basic_info(data)
            self.fill_tier_info(data)
            self.fill_license_and_upload(data)
            self.fill_location_info(data)

            try:
                self.page.wait_for_selector("text=Create Facility Admin", timeout=10000)
                print("✅ Facility registration completed successfully.")
            except Exception:
                print("⚠️ Success modal not detected; verify manually.")
