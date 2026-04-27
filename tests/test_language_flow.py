import time
import os
from pages.splash_page import SplashPage
from pages.language_pager import LanguagePager
from pages.terms_page import TermsPage
from pages.premium_page import PremiumPage


APP_ID = "com.vpn.fast.connect.safe.vpn"


def reset_app_data():
    os.system(f"adb shell pm clear {APP_ID}")


def restart_app(driver):
    driver.terminate_app(APP_ID)
    driver.activate_app(APP_ID)


def test_language_iteration(driver):

    splash = SplashPage(driver)
    lang_page = LanguagePager(driver)
    terms = TermsPage(driver)
    
    

    splash.wait_for_loader()

    total_languages = len(lang_page.get_languages())

    print(f"Total languages: {total_languages}")

    for i in range(total_languages):

        print(f"Testing language: {i}")

        lang_page.select_language_by_index(i)
        lang_page.click_continue()

        time.sleep(2)


        terms.accept_terms()

        

        

        # 🔥 FULL RESET (DATA CLEAR)
        reset_app_data()

        # 🔥 RESTART APP (CORRECT WAY)
        restart_app(driver)

        splash.wait_for_loader()