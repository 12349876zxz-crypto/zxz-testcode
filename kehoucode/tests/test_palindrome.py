
import pytest
from src.palindrome import is_palindrome, another_function

def test_empty_string_is_palindrome():
    """测试空字符串是回文。"""
    assert is_palindrome("") == True

def test_single_character_is_palindrome():
    """测试单个字符是回文。"""
    assert is_palindrome("a") == True
    assert is_palindrome("Z") == True

def test_simple_palindrome():
    """测试简单的回文字符串。"""
    assert is_palindrome("madam") == True
    assert is_palindrome("level") == True
    assert is_palindrome("Racecar") == True  # 忽略大小写

def test_palindrome_with_spaces_and_punctuation():
    """测试带空格和标点符号的回文字符串。"""
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("No lemon, no melon") == True

def test_non_palindrome():
    """测试非回文字符串。"""
    assert is_palindrome("hello") == False
    assert is_palindrome("world") == False
    assert is_palindrome("python") == False

def test_number_palindrome():
    """测试数字字符串回文。"""
    assert is_palindrome("12321") == True
    assert is_palindrome("12345") == False

def test_raises_type_error_for_non_string_input():
    """测试非字符串输入会引发 TypeError。"""
    with pytest.raises(TypeError, match="输入必须是字符串"):
        is_palindrome(123)
    with pytest.raises(TypeError, match="输入必须是字符串"):
        is_palindrome(None)
    with pytest.raises(TypeError, match="输入必须是字符串"):
        is_palindrome(['a', 'b'])

def test_another_function_greater():
    assert another_function(5, 3) == 2

def test_another_function_less_equal():
    assert another_function(3, 5) == 8
    assert another_function(5, 5) == 10