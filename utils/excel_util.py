import os
import openpyxl
from openpyxl import Workbook

FACILITY_FILE = "data/Facility_Creation.xlsx"
ADMIN_FILE = "data/Admin_Creation.xlsx"


def _init_excel(file, headers):
    if not os.path.exists("data"):
        os.makedirs("data")

    if not os.path.exists(file):
        wb = Workbook()
        ws = wb.active
        ws.append(headers)
        wb.save(file)


def save_facility_data_to_excel(data):
    """Save facility registration data to Excel sheet."""
    import openpyxl
    from openpyxl import Workbook

    file_path = "data/facility_data.xlsx"

    try:
        wb = openpyxl.load_workbook(file_path)
        sheet = wb.active
    except:
        wb = Workbook()
        sheet = wb.active
        sheet.append([
            "Facility Name", "Facility Type", "Email", "Phone",
            "Web URL", "Description", "Tier", "License No",
            "License Type", "Address Line 1", "State", "City", "Zip"
        ])

    sheet.append([
        data.get("facility_name"),
        data.get("facility_type"),
        data.get("email"),
        data.get("phone"),
        data.get("web_url"),
        data.get("description"),
        data.get("tier"),
        data.get("license_no"),
        data.get("license_type"),
        data.get("address_line1"),
        data.get("state"),
        data.get("city"),
        data.get("zip_code")
    ])

    wb.save(file_path)
    return file_path



def save_admin_data_to_excel(data: dict):
    headers = [
        "Timestamp", "Facility_Name", "Facility_Email",
        "Admin_Name", "Admin_Email", "Admin_Phone", "MPIN"
    ]

    _init_excel(ADMIN_FILE, headers)

    wb = openpyxl.load_workbook(ADMIN_FILE)
    ws = wb.active

    ws.append([
        data.get("timestamp"),
        data.get("facility_name"),
        data.get("facility_email"),
        data.get("admin_name"),
        data.get("admin_email"),
        data.get("admin_phone"),
        data.get("mpin"),
    ])

    wb.save(ADMIN_FILE)
