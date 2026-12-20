import pytest
import logging
logging.basicConfig(filename=r"C:\\Users\\guest1\\OneDrive\\Desktop\\Selenium_python_notes\\Logging\\a2_format.txt",
                    format='%(asctime)s: %(levelname)s: %(message)s',
                    level=logging.DEBUG)
'''
Try the basicConfig command without file name and check what is happening

time: level:message
'''
# logging.debug("This is a debug message")
# logging.info("This is a info message")
# logging.warning("This is a warning message")
# logging.error("This is a error message")

def setup_function(function): # runs before each method
    print("\n Launch Browser")

def teardown_function(function): # run after every test method
    print("\n Close Browser")

def test_one():
     logging.critical("This is a critical message")
     print("Test one Executed")

def test_two():
    print("Test two Executed")

def test_three():
    print("Test three executed")

def test_four():
    print("Test four Executed")

def test_five():
    print("Test five Executed")

def test_six():
    print("Test Six executed")

