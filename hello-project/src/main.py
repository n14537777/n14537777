"""
Hello Project - 主模块
"""


def greet(name: str, language: str = "zh") -> str:
    """生成多语言问候语"""
    greetings = {
        "zh": f"你好, {name}! 欢迎使用Hello Project.",
        "en": f"Hello, {name}! Welcome to Hello Project.",
        "ja": f"こんにちは, {name}! Hello Projectへようこそ."
    }
    return greetings.get(language, greetings["zh"])


def add(a: int, b: int) -> int:
    """计算两个数的和"""
    return a + b


def main():
    """主函数"""
    print(greet("世界"))
    print(f"1 + 2 = {add(1, 2)}")


if __name__ == "__main__":
    main()
