class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def is_loaded(self):
        return self.driver.find_element("id", "home_root").is_displayed()