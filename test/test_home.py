from playwright.sync_api import Page, expect

from pages.home import HomePage


def test_validateTheUIOfHomeScreen(amazonNavigation,page: Page):
    HomePageObj=HomePage(page)
    HomePageObj.verifyAmazonLogo()
    HomePageObj.verifySearchBox()
    HomePageObj.verifyItemsInCart()


def test_validate_EN_flag(page: Page,amazonNavigation):
    HomePageObj=HomePage(page)
    HomePageObj.verifyEnFlag()
