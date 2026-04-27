from appium.webdriver.common.appiumby import AppiumBy


class LanguagePager:

    def __init__(self, driver):
        self.driver = driver

    def select_language(self, name):
        self.driver.find_element(
            AppiumBy.XPATH,
            f'//android.widget.TextView[@resource-id="com.vpn.fast.connect.safe.vpn:id/languageName" and @text="{name}"]'
        ).click()

    def click_done(self):
        self.driver.find_element(
            AppiumBy.ID,
            "com.vpn.fast.connect.safe.vpn:id/btn_language"
        ).click()

    def is_page_open(self):
        return self.driver.find_element(
            AppiumBy.ID,
            "com.vpn.fast.connect.safe.vpn:id/btn_language"
        ).is_displayed()

    def complete_language_flow(self, language="English"):
        self.select_language(language)
        self.click_done()