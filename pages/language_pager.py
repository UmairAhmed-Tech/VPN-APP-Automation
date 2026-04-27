from appium.webdriver.common.appiumby import AppiumBy


class LanguagePager:

    def __init__(self, driver):
        self.driver = driver

    def get_languages(self):
        return self.driver.find_elements(
            AppiumBy.ID,
            "com.vpn.fast.connect.safe.vpn:id/languageLinearlayout"
        )

    def select_language_by_index(self, index):
        languages = self.get_languages()
        languages[index].click()

    def click_continue(self):
        self.driver.find_element(
            AppiumBy.ID,
            "com.vpn.fast.connect.safe.vpn:id/btn_language"
        ).click()