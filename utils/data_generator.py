from faker import Faker
import random

fake = Faker("en_IN")

def generate_facility_data():
    core = fake.company().split()[0]
    suffix = fake.random_element(["Hospital", "Medical Center", "Healthcare", "Clinic"])
    name = f"{core} {suffix}"

    phone = fake.msisdn()[:10]
    if phone[0] not in "6789":
        phone = "9" + phone[1:]

    domain = core.lower().replace(" ", "") + ".com"

    license_types = [
        "AERB Registration",
        "Biomedical Waste Disposal Authorization",
        "Blood Bank License",
        "Building Permit",
        "Clinical Establishment License",
        "Explosives License",
        "Fire NOC",
        "Lift License"
    ]

    return {
        "facility_name": name,
        "facility_type": "Hospital",
        "email": f"contact@{domain}",
        "phone": phone,
        "web_url": f"https://wwww.{domain}",
        "description": fake.catch_phrase(),
        "tier": "Tier 1",
        "license_no": fake.bothify("TN-HC-####"),
        "license_type": random.choice(license_types),   # RANDOM LICENSE TYPE HERE
        "address_line1": fake.street_address()
    }
