import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

pytestmark = pytest.mark.ui

def go_to_checkout_form(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()
    CartPage(inventory.page).checkout()
    return CheckoutPage(inventory.page)
    
def test_checkout_end_to_end(inventory):
    checkout = go_to_checkout_form(inventory)
    checkout.fill_info("Ada", "Lovelace", "75080")
    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    
@pytest.mark.parametrize(
    "first, last, postal, message",
    [
        ("", "Lovelace", "75080", "First Name is required"),
        ("Ada", "", "75080", "Last Name is required"),
        ("Ada", "Lovelace", "", "Postal Code is required"),
    ],
)

def test_checkout_requires_all_fields(inventory, first, last, postal, message):
    checkout = go_to_checkout_form(inventory)
    checkout.fill_info(first, last, postal)
    expect(checkout.error).to_contain_text(message)