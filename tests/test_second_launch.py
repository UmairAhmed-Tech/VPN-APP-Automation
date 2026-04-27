from pages.splash_page import SplashPage
from pages.premium_page import PremiumPage
from pages.home_page import HomePage

def test_second_launch(driver):

    splash = SplashPage(driver)
    premium = PremiumPage(driver)
    home = HomePage(driver)

    splash.wait_for_loader()

    premium = PremiumPage(driver)
    premium.close()

    assert home.is_loaded()