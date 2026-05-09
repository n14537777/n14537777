# Hello Project

一个简单的Python示例项目，用于演示Git工作流程。

## 项目结构

```
hello-project/
├── CHANGELOG.md           # 更新日志
├── config.json            # 配置文件
├── Dockerfile             # Docker容器化
├── Makefile               # 构建脚本
├── README.md              # 项目文档
├── requirements.txt       # 依赖列表
├── run.py                 # 启动脚本
├── src/
│   ├── __init__.py
│   ├── main.py            # 主程序（多语言问候）
│   └── utils.py           # 工具函数
└── tests/
    ├── __init__.py
    ├── test_main.py       # 主程序测试
    └── test_utils.py      # 工具函数测试
```

## 安装

```bash
pip install -r requirements.txt
```

或使用Makefile：

```bash
make install
```

## 运行

```bash
python run.py
# 或
make run
```

## 测试

```bash
python -m pytest tests/
# 或
make test
```

## Docker

```bash
docker build -t hello-project .
docker run hello-project
```

## 功能特性

- 多语言问候支持（中文/英文/日文）
- 工具函数模块（时间、数字格式化、阶乘计算）
- 完整的单元测试
- 项目配置管理
- Docker容器化支持

## 作者

- n14537777
