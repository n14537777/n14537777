.PHONY: help install test run clean

help: ## 显示帮助信息
	@echo "Hello Project - 可用命令:"
	@echo "  make install   安装依赖"
	@echo "  make test      运行测试"
	@echo "  make run       运行程序"
	@echo "  make clean     清理临时文件"

install: ## 安装Python依赖
	pip install -r requirements.txt

test: ## 运行单元测试
	python -m pytest tests/ -v

run: ## 运行程序
	python run.py

clean: ## 清理临时文件
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
