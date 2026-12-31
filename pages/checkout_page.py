from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.error = page.get_by_test_id("error")
        self.complete_header = page.get_by_test_id("complete-header")

    def fill_info(self, first: str, last: str, postal: str):
        self.page.get_by_test_id("firstName").fill(first)
        self.page.get_by_test_id("lastName").fill(last)
        self.page.get_by_test_id("postalCode").fill(postal)
        self.page.get_by_test_id("continue").click()

    def finish(self):
        self.page.get_by_test_id("finish").click()
