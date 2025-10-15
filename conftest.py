import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import utilities.custom_logger as cl
import logging

# Base URL for the application
BASE_URL = "https://www.letskodeit.com/"

@pytest.yield_fixture()
def setUp():
    """
    Setup before each test method
    """
    print("Running method level setUp")
    
    # Setup Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    # Maximize window and set implicit wait
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    # Navigate to base URL
    driver.get(BASE_URL)
    
    yield driver
    
    print("Running method level tearDown")
    driver.quit()


@pytest.fixture(scope="class")
def oneTimeSetUp(request):
    """
    Setup for the entire test class
    """
    print("Running oneTimeSetUp")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(BASE_URL)
    request.cls.driver = driver
    yield driver
    print("Running oneTimeTearDown")
    driver.quit()
    

