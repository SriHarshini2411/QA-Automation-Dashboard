
import pytest, time, os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

LOGIN_HTML = "C:\Users\vasanthi\OneDrive\Documents\HCL TRAINING\qa_automation\login_dashboard.html"

@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    time.sleep(3)
    driver.quit()

def wait(driver,by,val):
    return WebDriverWait(driver,10).until(EC.visibility_of_element_located((by,val)))

def test_valid_login(driver):
    driver.get("file:///"+LOGIN_HTML)
    wait(driver,By.ID,"username").send_keys("admin")
    driver.find_element(By.ID,"password").send_keys("admin123")
    driver.find_element(By.TAG_NAME,"button").click()
    assert "Successful" in wait(driver,By.ID,"message").text

def test_invalid_login(driver):
    driver.get("file:///"+LOGIN_HTML)
    wait(driver,By.ID,"username").send_keys("wrong")
    driver.find_element(By.ID,"password").send_keys("wrong")
    driver.find_element(By.TAG_NAME,"button").click()
    assert "Invalid" in wait(driver,By.ID,"message").text

def test_forgot_password(driver):
    driver.get("file:///"+LOGIN_HTML)
    driver.find_element(By.CLASS_NAME,"forgot").click()
    assert "Invalid Password" in wait(driver,By.ID,"message").text
