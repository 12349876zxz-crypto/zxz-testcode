# file: bank.py

def transfer(accountA, accountB, amount):
    """
    执行转账操作
    :param accountA: 转出账户 (dict)
    :param accountB: 转入账户 (dict)
    :param amount: 转账金额 (float/int)
    :return: True (如果成功)
    """
    # 检查金额是否为负数或零
    if amount <= 0:
        raise ValueError("转账金额必须为正数")
    
    # 检查余额是否充足
    if accountA['balance'] < amount:
        raise ValueError("余额不足")
    
    # 执行转账逻辑
    accountA['balance'] -= amount
    accountB['balance'] += amount
    
    return True