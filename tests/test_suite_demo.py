import sys
import os
# Add current directory AND parent directory to Python path so imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # tests directory
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # practice2 directory

import unittest
# from login.log_in_test import TestLogin  # pytest class, not unittest - commented out
# from courses.register_courses_tests import TestRegisterCourses  # pytest class, not unittest - commented out
from courses.register_courses_tests_multiple_data_set import TestRegisterCourses as TestRegisterCoursesMultipleData
from courses.register_courses_tests_csv_data import TestRegisterCoursesCSVData
from pages.login.login_page import LoginPage
from pages.courses.register_courses_pages import RegisterCoursesPage

#Get all tests from the test classes (only unittest.TestCase classes work)
# tc1 = unittest.TestLoader().loadTestsFromTestCase(TestLogin)  # pytest class, not unittest
# tc2 = unittest.TestLoader().loadTestsFromTestCase(TestRegisterCourses)  # pytest class, not unittest
tc3 = unittest.TestLoader().loadTestsFromTestCase(TestRegisterCoursesMultipleData)  # unittest.TestCase
tc4 = unittest.TestLoader().loadTestsFromTestCase(TestRegisterCoursesCSVData)  # unittest.TestCase
#Create a test suite combining all the test cases
smokeTest = unittest.TestSuite([tc3, tc4])

if __name__ == "__main__":
    #Run the test suite
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(smokeTest)
    