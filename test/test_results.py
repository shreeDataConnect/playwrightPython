from playwright.sync_api import Page, expect


def test_verifySerachScreen(page: Page,amazonNavigation):
    page.get_by_role("searchbox", name="Search Amazon.in").click()
    page.get_by_role("searchbox", name="Search Amazon.in").fill("iphone")
    page.get_by_role("button", name="Go", exact=True).click()
    expect(page.get_by_role("heading", name="Results", exact=True)).to_be_visible()
    expect(page.locator("#p_n_free_shipping_eligible-title")).to_contain_text("Eligible for Free Delivery")