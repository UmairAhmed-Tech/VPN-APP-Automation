from appium import webdriver
from appium.options.android import UiAutomator2Options
from config.capabilities import CAPS

class DriverFactory:

    @staticmethod
    def get_driver():
        options = UiAutomator2Options()
        options.load_capabilities(CAPS)

        driver = webdriver.Remote(
             command_executor="http://127.0.0.1:4723/wd/hub", 
            options=options
        )

        driver.implicitly_wait(10)
        return driver