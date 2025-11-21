# file: test_bank.py
import pytest
from bank import transfer

# 1. 测试点：跨用户正常转账
def test_transfer_normal():
    # 准备数据
    a = {"balance": 100}
    b = {"balance": 50}
    
    # 调用函数并断言返回值为 True
    assert transfer(a, b, 30) == True
    
    # 验证转账后的余额是否正确
    assert a["balance"] == 70  # 100 - 30
    assert b["balance"] == 80  # 50 + 30

# 2. 测试点：负数金额 (验证异常)
def test_transfer_negative():
    a = {"balance": 100}
    b = {"balance": 50}
    
    # 使用 pytest.raises 捕获预期的 ValueError
    with pytest.raises(ValueError) as excinfo:
        transfer(a, b, -10)
    
    # 可选：验证错误信息内容
    assert "转账金额必须为正数" in str(excinfo.value)

# 3. 测试点：余额不足 (验证异常)
def test_transfer_insufficient_balance():
    a = {"balance": 20}
    b = {"balance": 50}
    
    # 验证余额不足时是否抛出异常
    with pytest.raises(ValueError) as excinfo:
        transfer(a, b, 50)
        
    # 可选：验证错误信息内容
    assert "余额不足" in str(excinfo.value)
    