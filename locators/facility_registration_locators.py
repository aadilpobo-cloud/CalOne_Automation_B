# locators/facility_registration_locators.py

class FacilityRegistrationLocators:

    # ---------- Basic Info ----------
    FACILITY_NAME = {"role": "textbox", "name": "Facility Name"}
    FACILITY_TYPE_COMBO = {"role": "combobox", "name": "Facility Type"}  # filtered later
    EMAIL = {"role": "textbox", "name": "Email ID"}
    PHONE = {"role": "textbox", "name": "Phone Number"}
    WEB_URL = {"role": "textbox", "name": "Web URL"}
    DESCRIPTION = {"role": "textbox", "name": "Description"}
    NEXT_BTN = {"role": "button", "name": "Next"}

    # ---------- Tier ----------
    TIER_COMBO = {"role": "combobox", "name": "Tier"}

    # ---------- License ----------
    LICENSE_TYPE_COMBO = {"role": "combobox", "name": "License Type"}
    LICENSE_NO = {"role": "textbox", "name": "Enter The License Number"}
    FILE_INPUT = "input[type='file']"
    ADD_UPLOAD_BTN = {"role": "button", "name": "Add"}

    # ---------- Location ----------
    CREATE_BTN = {"role": "button", "name": "Create"}
    CREATE_ADMIN_BTN = {"role": "button", "name": "Create Facility Admin"}
