# locators/common_locators.py

class CommonLocators:

    # Generic Elements
    BUTTON_BY_NAME = lambda name: {"role": "button", "name": name}
    TEXTBOX_BY_NAME = lambda name: {"role": "textbox", "name": name}
    CHECKBOX_BY_NAME = lambda name: {"role": "checkbox", "name": name}
    COMBOBOX = {"role": "combobox"}
    OPTION_BY_NAME = lambda name: {"role": "option", "name": name}

    # File upload
    FILE_INPUT = "input[type='file']"

    # Generic text locator
    TEXT = lambda value: {"text": value}
