import time
import pytest

from pages.language_page import LanguagePage


# ---------------------------
# TC_01: Verify Language Page Opens
# ---------------------------
def test_language_page_opens(driver):
    lang = LanguagePage(driver)

    assert lang.is_page_open() == True


# ---------------------------
# TC_02: Select English Language
# ---------------------------
def test_select_english_language(driver):
    lang = LanguagePage(driver)

    lang.select_language("English")
    lang.click_done()

    time.sleep(3)


# ---------------------------
# TC_03: Select Urdu Language
# ---------------------------
def test_select_urdu_language(driver):
    lang = LanguagePage(driver)

    lang.select_language("Urdu")
    lang.click_done()

    time.sleep(3)


# ---------------------------
# TC_04: Complete Language Flow (Reusable Method)
# ---------------------------
def test_complete_language_flow(driver):
    lang = LanguagePage(driver)

    lang.complete_language_flow("English")

    time.sleep(3)


# ---------------------------
# TC_05: Verify No Crash on Multiple Taps
# ---------------------------
def test_multiple_taps_on_done(driver):
    lang = LanguagePage(driver)

    lang.select_language("English")

    for _ in range(5):
        lang.click_done()

    time.sleep(2)


# ---------------------------
# TC_06: Verify Language Selection Works
# ---------------------------
def test_language_selection_persists(driver):
    lang = LanguagePage(driver)

    lang.complete_language_flow("English")

    # After navigation, verify app moved forward
    assert "Terms" in driver.page_source or "Home" in driver.page_source


# ---------------------------
# TC_07: Negative Test - Without Selecting Language
# ---------------------------
def test_click_done_without_selection(driver):
    lang = LanguagePage(driver)

    lang.click_done()

    # App should either stay or show validation (depends on app behavior)
    assert lang.is_page_open()


# ---------------------------
# TC_08: Verify UI Stability
# ---------------------------
def test_language_page_ui_stability(driver):
    lang = LanguagePage(driver)

    assert lang.is_page_open()

    time.sleep(2)