# file: test_integration.py
import requests
import pytest

def test_order_api():
    # 目标 URL (Flask 默认运行在 5000 端口)
    url = "http://127.0.0.1:5000/order"
    
    # 发送 POST 请求，模拟下单 2 本书
    payload = {"item": "book", "qty": 2}
    res = requests.post(url, json=payload)
    
    # 断言 1: 状态码必须是 200
    assert res.status_code == 200
    
    # 断言 2: 返回的 JSON 中 success 字段为 True
    assert res.json()["success"] == True
    
    # (可选) 断言 3: 检查库存是否真的减少了 (10 - 2 = 8)
    assert res.json()["剩余库存"] == 8