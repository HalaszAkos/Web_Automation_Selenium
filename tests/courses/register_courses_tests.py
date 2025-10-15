import pytest
import time
from pages.login.login_page import LoginPage
from pages.courses.register_courses_pages import RegisterCoursesPage
import utilities.custom_logger as cl
import logging
import time

class TestRegisterCourses:
    log = cl.customLogger(logging.DEBUG)
    
    @pytest.fixture(autouse=True)
    def setUp(self):
        """Setup before each test - create page objects"""
        self.log.info("Setting up page objects")
        self.login_page = LoginPage(self.driver)
        self.register_courses_page = RegisterCoursesPage(self.driver)
        yield
        self.log.info("Test cleanup completed")

    @pytest.mark.usefixtures("oneTimeSetUp")
    def test_invalidEnrollment(self):
        # 1. Login (page objects already created in setUp)
        self.log.info("Starting test: test_invalidEnrollment")
        self.login_page.navigateToHomePage()
        self.login_page.login(email="test@email.com", password="abcabc")
        self.login_page.waitForElement("xpath", "//a[text()='ALL COURSES']")
        time.sleep(2)
        # 2. All Courses
        self.register_courses_page.clickAllCoursesLink()
        # 3. Search course
        time.sleep(2)
        self.register_courses_page.enterCourseName("automation")# enterCourseName already clicks the search button
        time.sleep(2)
        self.register_courses_page.selectCourseToEnroll("Complete Test Automation Bundle")        
        # 4. Enroll
        time.sleep(2)
        self.register_courses_page.clickEnrollButton()
        # 5. Enter fake card data
        time.sleep(2)
        self.register_courses_page.scrollToPaymentSection()
        time.sleep(5)
        self.register_courses_page.enterCardInfo(num="1234", exp="12/20", cv="12")
        # 6. Verify error message
        result = self.register_courses_page.verifyEnrollFailed()
        assert result, "Error message not displayed as expected"
        self.log.info("Error message verified") 
        
   
        