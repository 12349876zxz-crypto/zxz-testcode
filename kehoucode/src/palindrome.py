# src/palindrome.py
"""
这是一个用于判断字符串是否为回文的模块。
提供了一个 `is_palindrome` 函数来执行此检查。
"""

def is_palindrome(text):
    """
    判断给定的字符串是否为回文。
    回文是指一个正读和反读都一样的字符串。
    忽略大小写和非字母数字字符。
    """
    if not isinstance(text, str):
        raise TypeError("输入必须是字符串")

    # 过滤非字母数字字符并转换为小写
    processed_text = "".join(char.lower() for char in text if char.isalnum())

    # 判断是否为回文
    return processed_text == processed_text[::-1]


def another_function(x, y):
    """
    一个简单的辅助函数，用于增加代码覆盖率示例。
    如果 x > y 返回 x-y, 否则返回 x+y。
    """
    if x > y:
        return x - y
    # 移除了 else 关键字，Pylint 建议
    return x + y