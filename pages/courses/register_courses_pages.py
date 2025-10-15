from pages.base.basepage import BasePage
import utilities.custom_logger as cl
import logging
import time

'''
Register Courses Page Object
Contains all register courses related functionality
'''
class RegisterCoursesPage(BasePage):

    log = cl.customLogger(logging.DEBUG)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        
    # Locators
    #//a[text()='ALL COURSES']
    _all_courses_link = "//a[text()='ALL COURSES']"
    # id="search"
    _search_box = '//input[@id="search"]'
    #//*[@id="search"]/div/button
    _search_button = '//*[@id="search"]//button'
    #course title: //h4[contains(text(), 'Complete Test Automation Bundle')]
    _course_title = "//h4[contains(text(), 'Complete Test Automation Bundle')]"  # Dinamikus locator!
    #enroll_now: //a[text()='Enroll Now']
    _enroll_button = "//a[contains(text(),'Enroll Now')]"
    # Multiple possible card number locators
    _cc_num_options = [
        "cardnumber",                           # name="cardnumber"
        "card-number",                          # name="card-number"  
        "credit-card-number",                   # id="credit-card-number"
        "//input[contains(@placeholder, 'card')]",  # placeholder contains "card"
        "//input[contains(@class, 'card')]"    # class contains "card"
    ]
    #//*[@id="card-number"]
    _cc_num = "card-number"
    #card-expiry
    _cc_exp = "card-expiry"
    #card-cvc
    _cc_cvc ="card-cvc"
    #<span>Your card number is incomplete.</span>
    _error_message = "//span[contains(text(),'Your card number is incomplete')]"

    
    
    def clickAllCoursesLink(self):
        try:
            # Friss elem keresése minden alkalommal
            element = self.waitForElement("xpath", self._all_courses_link, timeout=10)
            element.click()
            self.log.info("Clicked on All Courses link")
        except:
            self.log.error("Failed to click All Courses link")
            
    def enterCourseName(self, name):
        # Wait a bit for the page to fully load
        time.sleep(3)
        self.log.info(f"Trying to enter course name: {name}")
        
        # Try to wait for search box to be ready
        element = self.waitForElement("xpath", self._search_box, timeout=10)
        if element:
            # Check if element is enabled
            if element.is_enabled():
                self.log.info("Search box is enabled, proceeding...")
                self.sendKeys(name, "xpath", self._search_box)
                self.log.info("Entered course name: " + name)
                
                # Click search button
                self.elementClick("xpath", self._search_button)
                self.log.info("Clicked on search button")
            else:
                self.log.error("Search box is disabled!")
        else:
            self.log.error("Search box not found!")
        
    def selectCourseToEnroll(self, courseName):
        dynamic_locator = f"//h4[contains(text(), '{courseName}')]"
        self.elementClick("xpath", dynamic_locator)
    
    def scrollToEnrollButton(self):
    # Scroll to enroll button if needed
        element = self.getElement("xpath", self._enroll_button)
        if element:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.log.info("Scrolled to enroll button")
            return element
        return None    
    
    def clickEnrollButton(self):
        element = self.scrollToEnrollButton()
        if element:
            self.elementClick("xpath", self._enroll_button)
            self.log.info("Clicked on Enroll button")
        else:
            self.log.error("Enroll button not found")
    
    #crolldownto payment section
    def scrollToPaymentSection(self):
        element = self.getElement("id", self._cc_num)
        if element:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.log.info("Scrolled to card info section")
            return element
        return None    
    
    def enterCardInfo(self, num, exp, cv):
        # Fresh element lookup for each field (avoid stale element)
        
        # Card Number
        time.sleep(1)  # wait a bit before number
        self.log.info("Entering card number...")
        #click in the field first
        self.elementClick("id", self._cc_num)
        time.sleep(1)  # wait a bit after click
        self.sendKeyAsActions(num, "id", self._cc_num)
        self.log.info("Entered card number")
        #read value if the entered number was succesfull
        entered_value = self.getElement("id", self._cc_num).get_attribute("value")
        self.log.info(f"Card number field now has value: {entered_value}")
        
        # Card Expiry  
        time.sleep(1)  # wait a bit before expiry
        self.log.info("Entering card expiry...")
        self.elementClick("id", self._cc_exp)
        time.sleep(1)  # wait a bit after click
        self.sendKeyAsActions(exp, "id", self._cc_exp)
        self.log.info("Entered card expiry")
        #read value if the entered expiry was succesfull
        entered_exp = self.getElement("id", self._cc_exp).get_attribute("value")
        self.log.info(f"Card expiry field now has value: {entered_exp}")
        
        
        # Card CVV
        time.sleep(1)  # wait a bit before CVV
        self.log.info("Entering card CVV...")
        self.elementClick("id", self._cc_cvc)
        time.sleep(1)  # wait a bit after click
        self.sendKeyAsActions(cv, "id", self._cc_cvc)
        self.log.info("Entered card CVV")
            #read value if the entered cvv was succesfull
        entered_cvv = self.getElement("id", self._cc_cvc).get_attribute("value")
        self.log.info(f"Card CVV field now has value: {entered_cvv}")

        return None
    
    def verifyEnrollFailed(self):
    #Verify that enrollment failed with error message
        try:
            # Várj, hogy megjelenjen a hiba üzenet
            element = self.waitForElement("xpath", self._error_message, timeout=10)
            if element:
                error_text = element.text
                self.log.info("Error message found: " + error_text)
                return True
            else:
                self.log.error("Error message not found")
                return False
        except:
            self.log.error("Exception while verifying error message")
            return False
    def scrollToTop(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        self.log.info("Scrolled to top of the page")
         