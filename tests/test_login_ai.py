# tests/test_login_ai.py
import pytest
from playwright.sync_api import sync_playwright
from locators.smart_locator import SmartLocator
from locators.locator_healer import find_with_healing

def test_login_ai_healing():
    sl = SmartLocator(
        key="login_button_ai",
        primary="button#wrong_id",
        fallbacks=["button#another_wrong_selector"],
        purpose="Click the Login button"
    )

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")

        el = find_with_healing(page, sl, test_name="test_login_ai_healing")
        page.fill('input#username', 'tomsmith')
        page.fill('input#password', 'SuperSecretPassword!')
        el.click()
        assert page.url.endswith("/secure")  # Example assertion
        browser.close()
