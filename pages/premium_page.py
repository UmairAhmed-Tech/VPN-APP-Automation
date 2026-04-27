from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy


class PremiumPage:
    def __init__(self, driver):
        self.driver = driver

    def close(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (AppiumBy.ID, "com.vpn.fast.connect.safe.vpn:id/crossLeft")
            )
        ).click()