from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def wait_for_password(driver):
    """Wait until a password appears in the output field."""
    WebDriverWait(driver, 10).until(
        lambda browser: browser.find_element(
            By.ID, "password-output"
        ).get_attribute("value") != ""
    )

    return driver.find_element(
        By.ID, "password-output"
    ).get_attribute("value")


def set_password_length(driver, length):
    """Set the password length through the UI slider."""
    slider = driver.find_element(By.ID, "password-length")

    driver.execute_script(
        "arguments[0].value = arguments[1];",
        slider,
        length
    )

    driver.execute_script(
        "arguments[0].dispatchEvent(new Event('input'));",
        slider
    )


def grant_clipboard_permissions(driver, live_server):
    """Grant Chrome permission to read and write clipboard data."""
    driver.execute_cdp_cmd(
        "Browser.grantPermissions",
        {
            "origin": live_server,
            "permissions": [
                "clipboardReadWrite",
                "clipboardSanitizedWrite"
            ]
        }
    )



def test_generate_password_successfully(live_server, driver):

    driver.get(live_server)

    # Verify page heading.
    heading = driver.find_element(By.TAG_NAME, "h1")
    assert heading.text == "Password Generator"

    # Click Generate Password.
    generate_button = driver.find_element(
        By.ID, "generate-btn"
    )
    generate_button.click()

    # Wait for password generation.
    WebDriverWait(driver, 10).until(
        lambda browser: browser.find_element(
            By.ID, "password-output"
        ).get_attribute("value") != ""
    )

    password = driver.find_element(
        By.ID, "password-output"
    ).get_attribute("value")

    assert password != ""
    assert len(password) == 12


# TC-002: Uppercase only
def test_generate_uppercase_password_only(live_server, driver):
    driver.get(live_server)

    for category in ["lowercase", "numbers", "symbols"]:
        driver.find_element(By.ID, category).click()

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 12
    assert password.isalpha()
    assert password.isupper()


# TC-003: Lowercase only
def test_generate_lowercase_password_only(live_server, driver):
    driver.get(live_server)

    for category in ["uppercase", "numbers", "symbols"]:
        driver.find_element(By.ID, category).click()

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 12
    assert password.isalpha()
    assert password.islower()


# TC-004: Numbers only
def test_generate_numbers_only(live_server, driver):
    driver.get(live_server)

    for category in ["uppercase", "lowercase", "symbols"]:
        driver.find_element(By.ID, category).click()

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 12
    assert password.isdigit()


# TC-005: Symbols only
def test_generate_symbols_only(live_server, driver):
    driver.get(live_server)

    for category in ["uppercase", "lowercase", "numbers"]:
        driver.find_element(By.ID, category).click()

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    allowed_symbols = "!@#$%^&*()-_=+[]{};:,.?/<>"

    assert len(password) == 12
    assert all(character in allowed_symbols for character in password)


# TC-006: Multiple character categories
def test_generate_password_with_multiple_categories(live_server, driver):
    driver.get(live_server)

    for category in ["lowercase", "symbols"]:
        driver.find_element(By.ID, category).click()

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 12
    assert any(character.isupper() for character in password)
    assert any(character.isdigit() for character in password)

    assert all(
        character.isupper() or character.isdigit()
        for character in password
    )


# TC-007: Minimum password length
def test_generate_password_minimum_length(live_server, driver):
    driver.get(live_server)

    set_password_length(driver, 8)

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 8


# TC-008: Maximum password length
def test_generate_password_maximum_length(live_server, driver):
    driver.get(live_server)

    set_password_length(driver, 64)

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 64


# TC-009: All character categories disabled
def test_generate_password_without_character_categories(live_server, driver):
    driver.get(live_server)

    for category in ["uppercase", "lowercase", "numbers", "symbols"]:
        driver.find_element(By.ID, category).click()

    driver.find_element(By.ID, "generate-btn").click()

    WebDriverWait(driver, 5).until(
        lambda browser: browser.find_element(
            By.ID, "message"
        ).text != ""
    )

    message = driver.find_element(By.ID, "message").text
    password = driver.find_element(
        By.ID, "password-output"
    ).get_attribute("value")

    assert "at least one character category" in message.lower()
    assert password == ""


# TC-010: Slider rejects length below minimum
def test_password_length_slider_rejects_value_below_minimum(
    live_server, driver
):
    driver.get(live_server)

    set_password_length(driver, 7)

    actual_value = int(
        driver.find_element(
            By.ID, "password-length"
        ).get_attribute("value")
    )

    assert actual_value == 8


# TC-011: Slider rejects length above maximum
def test_password_length_slider_rejects_value_above_maximum(
    live_server, driver
):
    driver.get(live_server)

    set_password_length(driver, 65)

    actual_value = int(
        driver.find_element(
            By.ID, "password-length"
        ).get_attribute("value")
    )

    assert actual_value == 64


# TC-012: Default UI configuration
def test_default_ui_configuration(live_server, driver):
    driver.get(live_server)

    assert driver.find_element(
        By.ID, "password-length"
    ).get_attribute("value") == "12"

    for category in ["uppercase", "lowercase", "numbers", "symbols"]:
        assert driver.find_element(
            By.ID, category
        ).is_selected()

    assert not driver.find_element(
        By.ID, "copy-btn"
    ).is_enabled()

    assert driver.find_element(
        By.ID, "password-output"
    ).get_attribute("value") == ""


# TC-013: Password length slider updates
def test_password_length_slider_updates(live_server, driver):
    driver.get(live_server)

    set_password_length(driver, 20)

    displayed_length = driver.find_element(
        By.ID, "length-value"
    ).text

    assert displayed_length == "20"


# TC-014: Copy generated password
def test_copy_generated_password(live_server, driver):
    driver.get(live_server)

    grant_clipboard_permissions(driver, live_server)

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    driver.find_element(By.ID, "copy-btn").click()

    WebDriverWait(driver, 5).until(
        lambda browser: "copied successfully" in
        browser.find_element(By.ID, "message").text.lower()
    )

    clipboard_content = driver.execute_async_script("""
        const callback = arguments[arguments.length - 1];
        navigator.clipboard.readText().then(callback);
    """)

    assert clipboard_content == password


# TC-016: Complete generation and copy workflow
def test_complete_generation_and_copy_workflow(live_server, driver):
    driver.get(live_server)

    grant_clipboard_permissions(driver, live_server)

    driver.find_element(By.ID, "generate-btn").click()

    password = wait_for_password(driver)

    assert len(password) == 12

    driver.find_element(By.ID, "copy-btn").click()

    WebDriverWait(driver, 5).until(
        lambda browser: "copied successfully" in
        browser.find_element(By.ID, "message").text.lower()
    )

    clipboard_content = driver.execute_async_script("""
        const callback = arguments[arguments.length - 1];
        navigator.clipboard.readText().then(callback);
    """)

    assert clipboard_content == password


# TS-007: Regenerate password using the same configuration

def test_regenerate_password_with_same_configuration(
    live_server, driver
):
    driver.get(live_server)

    for category in ["lowercase", "symbols"]:
        driver.find_element(By.ID, category).click()

    generate_button = driver.find_element(
        By.ID, "generate-btn"
    )

    # First generation.
    generate_button.click()

    first_password = wait_for_password(driver)

    assert len(first_password) == 12
    assert all(
        character.isupper() or character.isdigit()
        for character in first_password
    )

    # Second generation.
    generate_button.click()

    # Verify previous password is cleared.
    WebDriverWait(driver, 10).until(
    lambda browser: browser.find_element(
        By.ID, "password-output"
    ).get_attribute("value") == ""
)
    # Wait for the new password.
    second_password = wait_for_password(driver)

    assert len(second_password) == 12
    assert all(
        character.isupper() or character.isdigit()
        for character in second_password
    )
