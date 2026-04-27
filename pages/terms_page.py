class TermsPage:
    def __init__(self, driver):
        self.driver = driver

    def accept_terms(self):
        self.driver.find_element("id", "com.vpn.fast.connect.safe.vpn:id/btnAgree").click()

    def close_terms(self):
        self.driver.find_element("id", "com.vpn.fast.connect.safe.vpn:id/btnCross").click()



       