import re

import allure
from playwright.sync_api import Page, expect


class ShoppingCartPage:
    def __init__(self, page: Page) -> None:
        self.search_box = page.get_by_role("searchbox", name="Search Amazon.in")
        self.search_button = page.get_by_role("button", name="Go", exact=True)
        self.no_cost_emi_offer = page.locator("span").filter(
            has_text="Save extra with No Cost"
        )
        self.offer_card = page.locator("div").filter(
            has_text=re.compile(
                r"^Save extra with No Cost EMISave extra with No Cost EMI$"
            )
        ).first
        self.add_to_cart_button = page.locator("#a-autoid-3").get_by_role(
            "button", name="Add to cart"
        )
        self.cart_link = page.get_by_role("link", name="item in cart")
        self.cart_heading = page.get_by_role("heading", name="Shopping Cart")

    @allure.step("Search for {product}")
    def search_product(self, product: str) -> None:
        self.search_box.fill(product)
        self.search_button.click()

    @allure.step("Select a product with the No Cost EMI offer")
    def select_no_cost_emi_product(self) -> None:
        self.no_cost_emi_offer.nth(3).click()
        self.offer_card.click()

    @allure.step("Add the selected product to the cart")
    def add_product_to_cart(self) -> None:
        self.add_to_cart_button.click()

    @allure.step("Open the shopping cart")
    def open_cart(self) -> None:
        self.cart_link.click()

    @allure.step("Verify the shopping cart is displayed")
    def verify_cart_is_displayed(self) -> None:
        expect(self.cart_heading).to_be_visible()

    @allure.step("Verify the shopping cart is displayed")
    def verify_cartlogo_is_displayed(self) -> None:
            expect(self.cart_heading).to_be_visible()