from playwright.sync_api import Page

from pages.shoppingCart import ShoppingCartPage


def test_add_product_to_cart(page: Page, amazonNavigation) -> None:
    shopping_cart = ShoppingCartPage(page)

    shopping_cart.search_product("iphone")
    shopping_cart.select_no_cost_emi_product()
    shopping_cart.add_product_to_cart()
    shopping_cart.open_cart()
    shopping_cart.verify_cart_is_displayed()