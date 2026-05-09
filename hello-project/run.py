#!/usr/bin/env python3
"""
Hello Project 启动脚本
"""
import json
import sys
from pathlib import Path

from src.main import greet
from src.utils import get_current_time


def load_config():
    """加载配置文件"""
    config_path = Path(__file__).parent / "config.json"
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    """主函数"""
    config = load_config()

    print(f"欢迎使用 {config['app_name']} v{config['version']}")
    print(f"当前时间: {get_current_time()}")
    print("-" * 40)

    # 获取用户名
    if len(sys.argv) > 1:
        name = sys.argv[1]
    else:
        name = input("请输入你的名字: ")

    # 显示所有语言的问候
    for lang in config['settings']['supported_languages']:
        print(greet(name, lang))

    print("-" * 40)
    print("功能列表:")
    for feature, enabled in config['features'].items():
        status = "✓" if enabled else "✗"
        print(f"  {status} {feature}")


if __name__ == "__main__":
    main()
