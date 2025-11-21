# file: test_web_login.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 定义测试夹具：每次测试前打开浏览器，测试后关闭
@pytest.fixture
def driver():
    # 如果你用的是 Edge，这里改成 webdriver.Edge()
    driver = webdriver.Chrome() 
    driver.get("http://127.0.0.1:5002/login")
    driver.implicitly_wait(5) # 隐式等待
    yield driver
    driver.quit()

# 辅助函数：执行登录操作
def do_login(driver, username, password):
    if username:
        driver.find_element(By.ID, "username").send_keys(username)
    if password:
        driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(1) # 等待页面响应

# --- 对应 TC_001: 登录成功 ---
def test_login_success(driver):
    do_login(driver, "admin", "123456")
    msg = driver.find_element(By.ID, "message").text
    assert msg == "登录成功"
# --- 对应 TC_002: 密码错误 ---
def test_login_wrong_password(driver):
    do_login(driver, "admin", "wrongpass")
    msg = driver.find_element(By.ID, "message").text
    assert msg == "用户名或密码错误"

# --- 对应 TC_003: 用户不存在 ---
def test_login_invalid_user(driver):
    do_login(driver, "nobody", "123456")
    msg = driver.find_element(By.ID, "message").text
    assert msg == "用户名或密码错误"

# --- 对应 TC_004: 空值测试 ---
def test_login_empty(driver):
    do_login(driver, "", "")
    msg = driver.find_element(By.ID, "message").text
    assert msg == "用户名或密码不能为空"