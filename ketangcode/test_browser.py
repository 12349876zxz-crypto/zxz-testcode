# file: test_browser.py
from selenium import webdriver
import time

def check_login_page(driver, browser_name):
    """
    通用的测试逻辑：传入浏览器驱动，执行测试
    """
    print(f"\n====== 开始测试 {browser_name} 浏览器 ======")
    try:
        # 1. 访问登录页面 (注意端口是 5001)
        driver.get("http://127.0.0.1:5001/login")
        
        # 2. 打印标题确认页面加载
        print(f"[{browser_name}] 当前网页标题: {driver.title}")
        
        # 3. 断言检查
        assert "登录" in driver.page_source
        print(f"✅ {browser_name} 测试通过：页面包含‘登录’字样")
        time.sleep(2)
        
    except Exception as e:
        print(f"❌ {browser_name} 测试失败: {e}")
    finally:
        # 5. 关闭浏览器
        driver.quit()
        print(f"====== {browser_name} 测试结束 ======")

if __name__ == "__main__":
    # --- 第一轮：测试 Chrome ---
    try:
        driver_chrome = webdriver.Chrome()
        check_login_page(driver_chrome, "Chrome")
    except Exception as e:
        print(f"Chrome 启动失败 (可能是驱动问题): {e}")

    # --- 第二轮：测试 Edge (Windows 自带) ---
    try:
        print("\n正在启动 Edge 浏览器...")
        driver_edge = webdriver.Edge()
        check_login_page(driver_edge, "Edge")
    except Exception as e:
        print(f"Edge 启动失败 (可能是驱动问题): {e}")