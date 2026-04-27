from pages.splash_page import SplashPage
from pages.language_page import LanguagePage
from pages.terms_page import TermsPage
from pages.premium_page import PremiumPage
from pages.home_page import HomePage

def test_first_launch(driver):

    splash = SplashPage(driver)
    lang = LanguagePage(driver)
    terms = TermsPage(driver)
    premium = PremiumPage(driver)
    home = HomePage(driver)

    splash.wait_for_loader()

    lang.complete_language_flow("English")

    terms.accept_terms()

    premium = PremiumPage(driver)
    premium.close()

    assert home.is_loaded()