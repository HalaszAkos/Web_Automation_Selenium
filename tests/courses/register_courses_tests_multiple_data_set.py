import pytest
import time
from pages.login.login_page import LoginPage
from pages.courses.register_courses_pages import RegisterCoursesPage
import utilities.custom_logger as cl
import logging
from ddt import ddt, data, unpack
import unittest
BASE_URL = "https://www.letskodeit.com/"
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@ddt
class TestRegisterCourses(unittest.TestCase):  # <-- unittest.TestCase
    log = cl.customLogger(logging.DEBUG)
    
    '''  @pytest.fixture(autouse=True)
    def objectSetup(self,oneTimeSetUp):
        """Setup before each test - create page objects"""
        self.log.info("Setting up page objects")
        self.login_page = LoginPage(self.driver)
        self.register_courses_page = RegisterCoursesPage(self.driver)
         # 1. Login (page objects already created in setUp)
        self.log.info("Starting test: test_invalidEnrollment")
        self.login_page.navigateToHomePage()
        self.login_page.login(email="test@email.com", password="abcabc")
        self.login_page.waitForElement("xpath", "//a[text()='ALL COURSES']")
        time.sleep(2)       
        yield
        self.log.info("Test cleanup completed")'''
        
    @classmethod
    def setUpClass(cls):
        """Setup once before all tests - login once"""
        cls.log.info("Setting up class - Login once")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        driver.implicitly_wait(10)
        driver.get(BASE_URL)
        cls.driver = driver
        cls.login_page = LoginPage(cls.driver)
        cls.register_courses_page = RegisterCoursesPage(cls.driver)
         # 1. Login (page objects already created in setUp)
        cls.log.info("Starting test: test_invalidEnrollment")
        cls.login_page.navigateToHomePage()
        cls.login_page.login(email="test@email.com", password="abcabc")
        cls.login_page.waitForElement("xpath", "//a[text()='ALL COURSES']")
        time.sleep(2)       
        
  

    @pytest.mark.run(order=1)
    @data(("Complete Test Automation Bundle","1234","1228","123"),("TestNG Complete Bootcamp - Novice To Ninja","5678","1125","123"))
    @unpack
    def test_invalidEnrollment(self, courseName, ccNum, ccExp, ccCVV):
        
        # 2. All Courses
        self.register_courses_page.clickAllCoursesLink()
        # 3. Search course
        time.sleep(2)
        self.register_courses_page.enterCourseName(courseName)# enterCourseName already clicks the search button
        time.sleep(2)
        self.register_courses_page.selectCourseToEnroll(courseName)        
        # 4. Enroll
        time.sleep(2)
        self.register_courses_page.clickEnrollButton()
        # 5. Enter fake card data
        time.sleep(2)
        self.register_courses_page.scrollToPaymentSection()
        time.sleep(5)
        self.register_courses_page.enterCardInfo(num=ccNum, exp=ccExp, cv=ccCVV)
        # 6. Verify error message
        time.sleep(5)
        result = self.register_courses_page.verifyEnrollFailed()
        assert result, "Error message not displayed as expected"
        self.log.info("Error message verified") 
        #scroll up and click All Courses again for next iteration
        #scroll first
        self.register_courses_page.scrollToTop()
        self.register_courses_page.clickAllCoursesLink()
        time.sleep(2)
    
    @classmethod
    def tearDownClass(cls):
        cls.log.info("Tearing down class - Logging out once")
        #scroll first
        cls.register_courses_page.scrollToTop()
        cls.register_courses_page.clickAllCoursesLink()
        #quit driver
        cls.driver.quit()
        