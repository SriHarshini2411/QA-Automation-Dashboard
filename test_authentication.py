import pytest
import time
import logging
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --------------------------------------------------
# LOGGING SETUP
# --------------------------------------------------
logging.basicConfig(
    filename="execution.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# --------------------------------------------------
# PROFESSIONAL HTML LOGIN PAGE
# --------------------------------------------------
HTML_FILE = "login_dashboard.html"

HTML_CONTENT = """
<!DOCTYPE html>
<html>
<head>
<title>Enterprise Login</title>
<style>
body {
    font-family: Segoe UI, Arial;
    background: linear-gradient(135deg, #667eea, #764ba2);
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
}
.card {
    background: white;
    padding: 40px;
    width: 380px;
    border-radius: 16px;
    box-shadow: 0 25px 60px rgba(0,0,0,0.2);
}
h2 { text-align: center; color: #4f46e5; }
input {
    width: 100%;
    padding: 12px;
    margin: 12px 0;
    border-radius: 8px;
    border: 1px solid #c7d2fe;
}
button {
    width: 100%;
    padding: 12px;
    background: linear-gradient(135deg, #4f46e5, #6366f1);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 16px;
    cursor: pointer;
}
#message {
    margin-top: 15px;
    text-align: center;
    font-weight: bold;
}
.success { color: green; }
.error { color: red; }
.forgot {
    text-align: center;
    margin-top: 10px;
    color: #4338ca;
    cursor: pointer;
}
</style>

<script>
function login() {
    const u = document.getElementById("username").value;
    const p = document.getElementById("password").value;
    const msg = document.getElementById("message");

    if (u === "admin" && p === "admin123") {
        msg.textContent = "Login Successful!";
        msg.className = "success";
    } else {
        msg.textContent = "Invalid Username or Password";
        msg.className = "error";
    }
}

function forgotPassword() {
    const msg = document.getElementById("message");
    msg.textContent = "Invalid Password - Reset Failed";
    msg.className = "error";
}
</script>
</head>

<body>
<div class="card">
    <h2>Enterprise Login</h2>
    <input id="username" placeholder="Username">
    <input id="password" type="password" placeholder="Password">
    <button onclick="login()">Login</button>
    <div class="forgot" onclick="forgotPassword()">Forgot Password?</div>
    <div id="message"></div>
</div>
</body>
</html>
"""

with open(HTML_FILE, "w", encoding="utf-8") as f:
    f.write(HTML_CONTENT)

# --------------------------------------------------
# PYTEST FIXTURE
# --------------------------------------------------
@pytest.fixture
def driver():
    logging.info("Launching browser")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    time.sleep(5)
    driver.quit()
    logging.info("Browser closed")

# --------------------------------------------------
# WAIT UTILITY
# --------------------------------------------------
def wait(driver, by, value):
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((by, value))
    )

# --------------------------------------------------
# TEST 1: VALID LOGIN
# --------------------------------------------------
def test_valid_login(driver):
    logging.info("Running valid login test")
    driver.get(f"file:///{os.path.abspath(HTML_FILE)}")

    wait(driver, By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    msg = wait(driver, By.ID, "message").text
    assert "Successful" in msg

# --------------------------------------------------
# TEST 2: INVALID LOGIN
# --------------------------------------------------
def test_invalid_login(driver):
    logging.info("Running invalid login test")
    driver.get(f"file:///{os.path.abspath(HTML_FILE)}")

    wait(driver, By.ID, "username").send_keys("wrong")
    driver.find_element(By.ID, "password").send_keys("wrongpass")
    driver.find_element(By.TAG_NAME, "button").click()

    msg = wait(driver, By.ID, "message").text
    assert "Invalid" in msg

# --------------------------------------------------
# TEST 3: FORGOT PASSWORD → INVALID PASSWORD
# --------------------------------------------------
def test_forgot_password(driver):
    logging.info("Running forgot password test")
    driver.get(f"file:///{os.path.abspath(HTML_FILE)}")

    driver.find_element(By.CLASS_NAME, "forgot").click()
    msg = wait(driver, By.ID, "message").text

    assert "Invalid Password" in msg
