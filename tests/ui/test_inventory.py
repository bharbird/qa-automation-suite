import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

def test_catalog_shows_six_products(inventory):
    assert len(inventory.names()) == 6
    
def test_cart_badge_tracks_adds_and_removes(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.add_to_cart("sauce-labs-bike-light")
    expect(inventory.cart_badge).to_have_text("2")
    inventory.remove_from_cart("sauce-labs-backpack")
    expect(inventory.cart_badge).to_have_text("1")
    
def test_sort_price_low_to_high(inventory):
    inventory.sort_by("lohi")
    price = inventory.price()
    assert price == sorted(price)
    
def test_sort_name_z_to_a(inventory):
    inventory.sort_by("za")
    names = inventory.names()
    assert names == sorted(names, reverse=True)