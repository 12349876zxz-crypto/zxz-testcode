# file: test_resilience.py
import requests
import time

def test_db_failure_recovery():
    print("--- 开始容错性测试 (Resilience Test) ---")
    
    # 目标 URL (注意端口 5001)
    order_url = "http://127.0.0.1:5001/order"
    chaos_url = "http://127.0.0.1:5001/admin/db_switch"

    # 1. 制造故障：模拟切断数据库连接
    print("💥 正在模拟数据库中断...")
    requests.post(chaos_url, json={"action": "stop"})
    
    time.sleep(1) # 等一会

    # 2. 发起下单请求，预期系统报错 (503)
    print("🛒 尝试下单 (此时数据库已断开)...")
    res = requests.post(order_url, json={"item": "book", "qty": 1})
    
    print(f"服务器响应状态码: {res.status_code}")
    
    # 断言：状态码应该是 500 或 503，而不是 200
    assert res.status_code in (500, 503)
    print("✅ 故障检测通过：系统正确识别了数据库错误，未发生崩溃。")

    # 3. 恢复故障：模拟重启数据库
  
    print("🔧 正在恢复数据库连接...")
    requests.post(chaos_url, json={"action": "start"})
    
    time.sleep(1) # 等数据库“热身”

    # 4. 再次下单，预期成功 (200)
    print("🛒 再次尝试下单 (数据库已恢复)...")
    res2 = requests.post(order_url, json={"item": "book", "qty": 1})
    
    assert res2.status_code == 200
    print("✅ 恢复检测通过：业务已自动恢复正常。")

if __name__ == "__main__":
    test_db_failure_recovery()