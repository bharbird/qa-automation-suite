import re

import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


def test_login_succeeds_for_standard_user(page: Page):
    LoginPage(page).open().login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r"/inventory\.html"))


@pytest.mark.parametrize(
    "user, password, message",
    [
        ("locked_out_user", "secret_sauce", "locked out"),
        ("standard_user", "wrong_password", "do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_login_shows_error(page: Page, user, password, message):
    login = LoginPage(page).open()
    login.login(user, password)
    expect(login.error).to_contain_text(message)
