# conftest.py
import os
import shutil
import pytest
import allure
from datetime import datetime
from playwright.sync_api import sync_playwright


# ==========================================================
# 1️⃣ CLEAN OLD REPORTS BEFORE TEST RUN
# ==========================================================
def pytest_sessionstart(session):
    reports_path = "reports"
    if os.path.exists(reports_path):
        shutil.rmtree(reports_path)

    # Recreate required folders
    os.makedirs("reports/allure-results", exist_ok=True)


# ==========================================================
# 2️⃣ CREATE ALLURE ENVIRONMENT FILE
# ==========================================================
def pytest_configure(config):
    results_dir = "reports/allure-results"
    os.makedirs(results_dir, exist_ok=True)

    with open(os.path.join(results_dir, "environment.properties"), "w") as f:
        f.write("Project=CALONE Automation Framework\n")
        f.write("Module=Facility Registration\n")
        f.write(f"Execution Time={datetime.now()}\n")


# ==========================================================
# 3️⃣ PLAYWRIGHT FIXTURES
# ==========================================================
@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture()
def page(playwright_instance, request):
    browser_name = request.config.getoption("--browser")
    browser_name = browser_name[0] if isinstance(browser_name, list) else browser_name

    browser = getattr(playwright_instance, browser_name).launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    yield page

    context.close()
    browser.close()


# ==========================================================
# 4️⃣ SCREENSHOT ON FAILURE
# ==========================================================
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == "call" and result.failed:
        page = item.funcargs.get("page", None)
        if page:
            try:
                screenshot = page.screenshot(full_page=True)
                allure.attach(
                    screenshot,
                    name="Failure Screenshot",
                    attachment_type=allure.attachment_type.PNG
                )
            except:
                pass


# ==========================================================
# 5️⃣ GENERATE ALLURE REPORT + ZIP
# ==========================================================
def pytest_sessionfinish(session, exitstatus):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = f"reports/run_{timestamp}"

    results_dir = "reports/allure-results"
    final_report_dir = f"{run_dir}/allure-report"

    os.makedirs(run_dir, exist_ok=True)

    # Generate HTML report
    os.system(f"allure generate {results_dir} -o {final_report_dir} --clean")

    print(f"\n📊 Allure HTML Generated: {final_report_dir}")

    # Create ZIP file of the report
    zip_path = f"{run_dir}/allure-report.zip"
    import zipfile

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(final_report_dir):
            for file in files:
                full_path = os.path.join(root, file)
                arcname = os.path.relpath(full_path, final_report_dir)
                zipf.write(full_path, arcname)

    print(f"📦 ZIP Report Generated: {zip_path}")
