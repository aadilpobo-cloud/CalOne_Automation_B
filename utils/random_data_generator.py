from faker import Faker
import random

fake = Faker("en_IN")  # Indian context for better names, phones, addresses


# ----------------------------
# Generate facility data
# ----------------------------
def generate_facility_data():
    # Facility name formatted cleanly
    facility_core = fake.company().split()[0]   # Only first clean word
    facility_suffix = random.choice(["Hospital", "Medical Center", "Healthcare", "Clinic"])

    facility_name = f"{facility_core} {facility_suffix}"

    # Clean email domain
    domain = facility_core.lower() + ".com"

    return {
        "facility_name": facility_name,
        "facility_type": "Hospital",

        # Proper official email
        "email": f"contact@{domain}",

        # Valid Indian phone
        "phone": fake.msisdn()[0:10] if fake.msisdn()[0] in "6789" else "9" + fake.msisdn()[1:10],

        # Clean URL
        "web_url": f"https://www.{domain}",

        # Short meaningful description
        "description": fake.catch_phrase(),

        # Tier always valid
        "tier": "Tier 1",

        # License number realistic pattern
        "license_no": fake.bothify("TN-HC-####"),

        "license_type": "Government",

        # Realistic street address
        "address_line1": fake.street_address()
    }


# ----------------------------
# Generate Admin data
# ----------------------------
def generate_admin_data(facility_email: str):
    name = fake.name()

    # Extract domain from facility email
    domain = facility_email.split("@")[-1]

    # Clean email from name
    admin_email = (
        name.lower()
        .replace(" ", ".")
        .replace("'", "")
        .replace(",", "")
        + f"@{domain}"
    )

    # Valid Indian phone number
    phone = fake.msisdn()[:10]
    if phone[0] not in "6789":
        phone = "9" + phone[1:]

    return {
        "admin_name": name,
        "admin_email": admin_email,
        "admin_phone": phone,
        "mpin": "123456"
    }
