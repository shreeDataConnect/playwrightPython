import allure
from playwright.sync_api import Page, expect

class HomePage:
    def __init__(self,page):
        self.accountsNdlist=page.get_by_role("link", name="Hello, sign in Account & Lists")
        self.searchTextBox=page.get_by_role("searchbox", name="Search Amazon.in")
        self.amazonLogo=page.get_by_role("link", name="Amazon.in")
        self.itemsInCart=page.get_by_role("link", name="items in cart")
        self.enFlag=page.locator("//div[text()='EN']")

    @allure.step("clickOnAccountNdList")
    def clickOnAccountNdList(self):
        self.accountsNdlist.click()

    @allure.step("verifySearchBox")
    def verifySearchBox(self):
        expect(self.searchTextBox).to_be_visible()

    @allure.step("verifyAmazonLogo")
    def verifyAmazonLogo(self):
        expect(self.amazonLogo).to_be_visible()    

    @allure.step("verifyItemsInCart")
    def verifyItemsInCart(self):
        # expect(self.itemsInCart).to_be_visible()
        expect(self.itemsInCart).not_to_be_visible()

    @allure.step("verifyEnFlag")
    def verifyEnFlag(self):
        expect(self.enFlag).to_be_visible()