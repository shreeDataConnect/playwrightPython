import allure
from playwright.sync_api import Page, expect
class Auth:
    def __init__(self,page):
        self.emailTextBox=page.get_by_role("textbox", name="Enter mobile number or email")
        self.continueBtn=page.get_by_role("button", name="Continue")
        self.pwdTextBox=page.get_by_role("textbox", name="Password")
        self.signInBtn=page.get_by_role("button", name="Sign in")
        self.incPwdErrText=page.get_by_text("Your password is incorrect")

    @allure.step("enterEmail")
    def enterEmail(self,emailId: str):
        self.emailTextBox.fill(emailId)

    @allure.step("clickContinue")
    def clickContinue(self):
        self.continueBtn.click()
        
    @allure.step("fillPassword")
    def enterPassword(self,pwd: str):
        self.pwdTextBox.fill(pwd)

    @allure.step("clickSignIn")
    def clickSignIn(self):
        self.signInBtn.click()
        
    @allure.step("validateInCorrectPwdError")
    def validateInCorrectPwdError(self):
        expect(self.incPwdErrText).to_be_visible()
    
    