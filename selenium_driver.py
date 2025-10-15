from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import *
import utilities.custom_logger as cl
import logging
import time
from selenium.webdriver.common.action_chains import ActionChains

class SeleniumDriver():
    
    log = cl.customLogger(logging.DEBUG)  # <-- Itt használd a loggered!

    # Konstruktor
    def __init__(self, driver):
        self.driver = driver
    
    # Függvények  
    #getByType: Convert string to By type 
    def getByType(self, locatorType):
        locatorType = locatorType.lower()
        if locatorType == "id":
            return By.ID
        elif locatorType == "name":
            return By.NAME
        elif locatorType == "xpath":
            return By.XPATH
        elif locatorType == "css":
            return By.CSS_SELECTOR
        elif locatorType == "class":
            return By.CLASS_NAME
        elif locatorType == "link":
            return By.LINK_TEXT
        else:
            self.log.info("Locator type " + locatorType +
                          " not correct/supported")
        return False

# getElement: Locate an element on the page
    def getElement(self, locatorType, locatorValue):
        byType = self.getByType(locatorType)
        if byType:
            try:
                element = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((byType, locatorValue))
                )
                self.log.info("Element found: " + locatorValue)
                return element
            except TimeoutException:
                self.log.error("Element not found: " + locatorValue)
                return False
        return False
    
    # elementClick: Click on an element
    def elementClick(self, locatorType, locatorValue):
        element = self.getElement(locatorType, locatorValue)
        if element:
            try:
                element.click()
                self.log.info("Clicked on element: " + locatorValue)
            except Exception as e:
                self.log.error("Cannot click on the element: " + locatorValue + " - " + str(e))
        else:
            self.log.error("Element not found to click: " + locatorValue)
        
    # sendKeys: Send keys to an element
    def sendKeys(self, data, locatorType, locatorValue):
        element = self.getElement(locatorType, locatorValue)
        if element:
            try:
                element.clear()
                element.send_keys(data)
                self.log.info("Sent data on element: " + locatorValue)
            except Exception as e:
                self.log.error("Cannot send data on the element: " + locatorValue + " - " + str(e))
        else:
            self.log.error("Element not found to send data: " + locatorValue)
    
    def sendKeyAsActions(self, data, locatorType, locatorValue):
        element = self.getElement(locatorType, locatorValue)  # <-- HIÁNYZIK
        if element:                                           # <-- HIÁNYZIK
            try:                                              # <-- HIÁNYZIK
                actions = ActionChains(self.driver)           # <-- self.driver
                actions.click(element)                        # element már definiálva
                for char in data:
                    actions.send_keys(char)
                    actions.pause(0.1)
                actions.perform()
                self.log.info("Sent data with actions on element: " + locatorValue)  # <-- HIÁNYZIK
            except Exception as e:                            # <-- HIÁNYZIK
                self.log.error("Cannot send data with actions: " + locatorValue + " - " + str(e))  # <-- HIÁNYZIK
        else:                                                 # <-- HIÁNYZIK
            self.log.error("Element not found for actions: " + locatorValue)  # <-- HIÁNYZIK
        
    # isElementPresent: Check if an element is present
    def isElementPresent(self, locatorType, locatorValue):
        element = self.getElement(locatorType, locatorValue)
        if element:
            self.log.info("Element is present: " + locatorValue)
            return True
        else:
            self.log.info("Element is not present: " + locatorValue)
            return False
        
    # waitForElement: Wait for an element to be clickable
    def waitForElement(self, locatorType, locatorValue, timeout=10, pollFrequency=0.5):
        byType = self.getByType(locatorType)
        element = None
        try:
            wait = WebDriverWait(self.driver, timeout, poll_frequency=pollFrequency,
                                 ignored_exceptions=[NoSuchElementException,
                                                     ElementNotVisibleException,
                                                     ElementNotSelectableException])
            element = wait.until(EC.element_to_be_clickable((byType, locatorValue)))
            self.log.info("Element appeared on the web page: " + locatorValue)
        except TimeoutException:
            self.log.error("Element did not appear on the web page: " + locatorValue)
        return element