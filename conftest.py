import re
import sqlite3
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

USER = "standard_user"
PASSWORD = "secret_sauce"

@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright):
    playwright.selectors.set_test_id_attribute("data-test")

@pytest.fixture
def inventory(page) -> InventoryPage:
    """A browser already logged in and is sitting on the products page"""
    LoginPage(page).open().login(USER, PASSWORD)
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    return InventoryPage(page)

@pytest.fixture(scope="session")
def db():
    """In-memory SQLite database holding the expected product catalog."""
    conn = sqlite3.connect(":memory:")
    conn.executescript((Path(_file_).parent / "data" / "schema.sql").read_text())
    yield conn
    conn.close()
