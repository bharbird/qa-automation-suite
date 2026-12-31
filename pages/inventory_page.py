from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.sort_dropdown = page.get_by_test_id("product-sort-container")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.cart_link = page.get_by_test_id("shopping-cart-link")

    def names(self) -> list[str]:
        return self.page.get_by_test_id("inventory-item-name").all_inner_texts()

    def price(self) -> list[float]:
        texts = self.page.get_by_test_id("inventory-item-price").all_inner_texts()
        return[float(t.replace("$", " ")) for t in texts]

    def sort_by(self, option: str):
        """option: az, za, lohi, or hilo"""
        self.sort_dropdown.select_option(option)

    def add_to_cart(self, slug: str):
        self.page.get_by_test_id(f"add-to-cart-{slug}").click()

    def remove_from_cart(self, slug: str):
        self.page.get_by_test_id(f"remove-{slug}").click()

    def open_cart(self):
        self.cart_link.click()
