import json
from pathlib import Path
from playwright.sync_api import Page
from .smart_locator import SmartLocator
from ai.ai_locator_finder import ask_ai_for_selector
from utils.logger import log_test_step

HEALED_LOCATORS_PATH = Path(__file__).parent.parent / "data" / "healed_locators.json"
INVALID_SELECTORS = ["html", "body", "div"]

def load_healed():
    if HEALED_LOCATORS_PATH.exists():
        try:
            with open(HEALED_LOCATORS_PATH, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_healed(key, selector):
    data = load_healed()
    data[key] = selector
    HEALED_LOCATORS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(HEALED_LOCATORS_PATH, "w") as f:
        json.dump(data, f, indent=4)

def find_with_healing(page: Page, sl: SmartLocator, test_name="UNKNOWN_TEST", force_ai=False):
    """
    Try primary -> AI for locator healing.
    Saves healed selectors to JSON.
    """
    healed = load_healed().get(sl.key)
    if healed and not force_ai:
        log_test_step(test_name, f"Using previously healed selector for {sl.key}", extra=healed)
        return page.locator(healed)

    # Try primary only
    try:
        loc = page.locator(sl.primary)
        if loc.count() > 0:
            log_test_step(test_name, f"Primary selector succeeded for {sl.key}", extra=sl.primary)
            save_healed(sl.key, sl.primary)
            return loc
    except Exception:
        log_test_step(test_name, f"Primary selector failed for {sl.key}", status="WARN", extra=sl.primary)

    # AI healing
    log_test_step(test_name, f"Calling AI for healing selector {sl.key}")
    ai_selector = ask_ai_for_selector(page.content(), sl.primary, sl.purpose)
    loc = page.locator(ai_selector)
    if loc.count() > 0:
        save_healed(sl.key, ai_selector)
        log_test_step(test_name, f"AI healing succeeded for {sl.key}", extra=ai_selector)
        return loc

    raise Exception(f"AI healing failed for {sl.key}. Returned: {ai_selector}")
