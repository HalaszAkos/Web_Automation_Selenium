import pytest
from pages.login.login_page import LoginPage
import utilities.custom_logger as cl
import logging

class TestLogin:
    
    log = cl.customLogger(logging.DEBUG)
    
    @pytest.mark.usefixtures("oneTimeSetUp")
    def test_valid_login(self):
        
        print("=== TESZT ELINDUL ===")  # <-- Adj hozzá ilyet!

        self.log.info("Starting test: test_valid_login")
        login_page = LoginPage(self.driver)
        login_page.navigateToHomePage()
        login_page.login(email="test@email.com", password="abcabc")
        self.log.info("Completed test: test_valid_login")