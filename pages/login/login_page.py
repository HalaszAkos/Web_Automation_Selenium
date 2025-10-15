from pages.base.basepage import BasePage
import utilities.custom_logger as cl
import logging

class LoginPage(BasePage):
    
    log = cl.customLogger(logging.DEBUG)
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        
    # Locators (itt vannak az elemek, amikkel dolgozni fogunk)
    _login_link = "//a[@href='/login']"
    _email_field = "email"
    _password_field = "login-password"
    _login_button = "login"
    
    
    # Functions (itt vannak a funkciók, amiket végre akarunk hajtani)
    
    def navigateToHomePage(self):
        """Navigate to the home page"""
        self.driver.get("https://letskodeit.com")
        self.log.info("Navigated to home page")
        
    def clickLoginLink(self):
        self.elementClick("xpath", self._login_link)
        self.log.info("Clicked on Login link")
        
    def enterEmail(self, email):
        self.sendKeys(email, "id", self._email_field)
        self.log.info("Entered email: " + email)
        
    def enterPassword(self, password):
        self.sendKeys(password, "id", self._password_field)
        self.log.info("Entered password")
        
    def clickLoginButton(self):
        self.elementClick("id", self._login_button)
        self.log.info("Clicked on Login button")
        
    # Complete login process:
    def login(self, email, password):
        self.clickLoginLink()
        self.enterEmail(email)
        self.enterPassword(password)
        self.clickLoginButton()
        self.log.info("Login completed with email: " + email)