import allure
from playwright.sync_api import Page, expect


class OrdersPage:
    def __init__(self, page: Page) -> None:
        self.returns_orders_link = page.get_by_role(
            "link", name="Returns & Orders"
        )
        self.sign_in_heading = page.get_by_role("heading", name="Sign in")

    @allure.step("Open Returns & Orders")
    def open_orders(self) -> None:
        self.returns_orders_link.click()

    @allure.step("Verify Amazon requires sign-in to view orders")
    def verify_sign_in_required(self) -> None:
        expect(self.sign_in_heading).to_be_visible()
