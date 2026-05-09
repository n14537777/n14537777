"""
测试主模块
"""
from src.main import greet, add


def test_greet():
    """测试问候函数"""
    # 测试中文问候
    result = greet("张三")
    assert result == "你好, 张三! 欢迎使用Hello Project."

    # 测试英文问候
    result = greet("John", "en")
    assert result == "Hello, John! Welcome to Hello Project."

    # 测试日文问候
    result = greet("太郎", "ja")
    assert result == "こんにちは, 太郎! Hello Projectへようこそ."


def test_add():
    """测试加法函数"""
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_add_negative_numbers():
    """测试负数加法"""
    assert add(-5, -3) == -8
