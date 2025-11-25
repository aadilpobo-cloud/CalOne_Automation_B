# pages/base_page.py

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeout
import allure


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # -------------------------------------------
    # Safe click
    # -------------------------------------------
    def click(self, locator):
        locator.wait_for(state="visible", timeout=10000)
        locator.click()

    # -------------------------------------------
    # Safe fill
    # -------------------------------------------
    def fill(self, locator, value):
        locator.wait_for(state="visible", timeout=10000)
        locator.fill(str(value))

    # -------------------------------------------
    # Screenshot Helper (Required for Facility Flow)
    # -------------------------------------------
    def screenshot_attach(self, name: str = "Screenshot"):
        try:
            img = self.page.screenshot(full_page=True)
            allure.attach(
                img,
                name=name,
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Screenshot attach failed: {e}")

    # -------------------------------------------
    # Wait until dropdown options appear
    # -------------------------------------------
    def wait_for_role_options(self, timeout=10000):
        try:
            self.page.wait_for_selector("role=option", timeout=timeout)
        except PlaywrightTimeout:
            raise Exception("Dropdown options not loaded in time.")

    # -------------------------------------------
    # Select option from dropdown
    # -------------------------------------------
    def select_role_option(self, option_text: str):
        try:
            self.page.get_by_role("option", name=option_text).click()
        except PlaywrightTimeout:
            raise Exception(f"Option '{option_text}' not found in dropdown.")

    # -------------------------------------------
    # Get all dropdown options
    # -------------------------------------------
    def get_role_options(self):
        return self.page.locator("role=option").all_inner_texts()

    # -------------------------------------------
    # Select first matching option
    # -------------------------------------------
    def select_first_available(self, allowed_list):
        options = self.get_role_options()
        for item in allowed_list:
            if item in options:
                self.page.get_by_role("option", name=item).click()
                return item
        # fallback – pick first available
        if options:
            self.page.get_by_role("option", name=options[0]).click()
            return options[0]
        return None

    # -------------------------------------------
    # Wait for text to appear
    # -------------------------------------------
    def wait_for_text(self, text: str, timeout=10000):
        self.page.wait_for_selector(f"text={text}", timeout=timeout)
    # -------------------------------------------
    # Wait + Click (Used in Facility List Page)
    # -------------------------------------------
    def wait_and_click(self, locator, timeout=10000):
        locator.wait_for(state="visible", timeout=timeout)
        locator.click()

