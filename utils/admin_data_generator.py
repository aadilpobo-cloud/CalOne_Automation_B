from faker import Faker
from utils.file_generator import generate_temp_image_file

fake = Faker("en_IN")


def generate_admin_popup_data(domain: str):
    name = fake.name()

    email_clean = (
        name.lower()
        .replace(" ", ".")
        .replace("'", "")
        .replace(",", "")
    )

    phone = fake.msisdn()[:10]
    if phone[0] not in "6789":
        phone = "9" + phone[1:]

    return {
        "admin_name": name,
        "admin_email": f"{email_clean}@{domain}",
        "admin_phone": phone,
        "mpin": "123456"
    }
