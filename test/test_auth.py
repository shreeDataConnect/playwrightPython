from playwright.sync_api import Page, expect

from pages.auth import Auth
from pages.home import HomePage
from utils.jsonHandling import getJsonFileValues


def test_validatePositiveLogin(page: Page,amazonNavigation):
    HomePageObj=HomePage(page)
    AuthObj=Auth(page)

    HomePageObj.clickOnAccountNdList()
    # hard cod eemail id
    # AuthObj.enterEmail("shrikanthspr@gmail.com")

    # sending values from json file
    credentials=getJsonFileValues("testData\\creds.json")
    AuthObj.enterEmail(credentials["username"])
    AuthObj.clickContinue()
    AuthObj.enterPassword("Neemkarolibaba1@")
    AuthObj.clickSignIn()
    HomePageObj.verifySearchBox()

def test_validateNegativeLogin(page: Page,amazonNavigation):
    HomePageObj=HomePage(page)
    AuthObj=Auth(page)
    
    HomePageObj.clickOnAccountNdList()
    AuthObj.enterEmail("shrikanthspr@gmail.com")
    AuthObj.clickContinue()
    AuthObj.enterPassword("1@")
    AuthObj.clickSignIn()
    AuthObj.validateInCorrectPwdError()
    # expect(page.locator("#auth-error-message-box")).to_contain_text("Your password is incorrect")