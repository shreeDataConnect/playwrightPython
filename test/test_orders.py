from playwright.sync_api import Page

from pages.orders import OrdersPage


def test_returns_orders_requires_sign_in(
    page: Page, amazonNavigation
) -> None:
    orders_page = OrdersPage(page)

    orders_page.open_orders()
    orders_page.verify_sign_in_required()
