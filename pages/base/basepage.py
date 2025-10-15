'''Base Page Class
It implements methods which are common to all the pages throughout the application
This class needs to be inherited by all the page classes
Magyarul: Ez az alap oldal osztály
Minden oldal osztály ezt örökli
Itt vannak a közös metódusok, pl. getTitle(), verifyPageTitle(), stb.
'''

from selenium_driver import SeleniumDriver
import utilities.custom_logger as cl
import logging

class BasePage(SeleniumDriver):
    
    log = cl.customLogger(logging.DEBUG)
    
    def __init__(self, driver):
        """
        Inits BasePage class

        Returns:
            None
        """
        super().__init__(driver)
        self.driver = driver
        
    def verifyPageTitle(self, titleToVerify):
        """
        Verify the page Title

        Parameters:
            titleToVerify: Title on the page that needs to be verified
        """
        try:
            actualTitle = self.driver.title
            if titleToVerify.lower() in actualTitle.lower():
                self.log.info("Page title is correct: " + actualTitle)
                return True
            else:
                self.log.error("Page title is incorrect. Expected: " + titleToVerify + ", Actual: " + actualTitle)
                return False
        except:
            self.log.error("Failed to get page title")
            return False