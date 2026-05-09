"""
测试工具函数模块
"""
import pytest
from src.utils import get_current_time, format_number, calculate_factorial


def test_get_current_time():
    """测试获取当前时间"""
    result = get_current_time()
    assert len(result) == 19  # YYYY-MM-DD HH:MM:SS
    assert result[4] == '-'
    assert result[7] == '-'
    assert result[13] == ':'
    assert result[16] == ':'


def test_format_number():
    """测试数字格式化"""
    assert format_number(1000) == "1,000"
    assert format_number(1000000) == "1,000,000"
    assert format_number(123) == "123"
    assert format_number(0) == "0"


def test_calculate_factorial():
    """测试阶乘计算"""
    assert calculate_factorial(0) == 1
    assert calculate_factorial(1) == 1
    assert calculate_factorial(5) == 120
    assert calculate_factorial(10) == 3628800


def test_calculate_factorial_negative():
    """测试负数阶乘抛出异常"""
    with pytest.raises(ValueError, match="负数没有阶乘"):
        calculate_factorial(-1)
