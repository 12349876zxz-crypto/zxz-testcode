# file: test_sql_injection.py
import requests

def test_sql_injection():
    print("--- 开始进行 SQL 注入安全性测试 ---")
    
    # 1. 目标 URL (注意：一定要改成 5001)
    url = "http://127.0.0.1:5001/login"
    
    # 2. 构造恶意的 Payload (攻击载荷)
    # ' OR 1=1 -- 是经典的万能钥匙，试图绕过密码验证
    payload = {"username": "' OR 1=1 --", "password": "任意密码"}
    
    # 3. 发送攻击请求
    res = requests.post(url, json=payload)
    
    print(f"发送恶意用户名: {payload['username']}")
    print(f"服务器响应状态码: {res.status_code}")
    print(f"服务器响应内容: {res.text}")

    # 4. 验证结果 (断言)
    # PPT 的要求是：如果服务器返回 400 错误，或者响应里包含 "error"，说明系统防御成功（没被黑进去）。
    assert res.status_code == 400 or "error" in res.text.lower()
    
    print("✅ 安全性测试通过：服务器成功拦截了 SQL 注入攻击！")

if __name__ == "__main__":
    test_sql_injection()