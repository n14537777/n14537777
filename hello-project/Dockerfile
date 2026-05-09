FROM python:3.9-slim

WORKDIR /app

# 复制依赖文件
COPY requirements.txt .

# 安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目文件
COPY . .

# 运行测试
RUN python -m pytest tests/ -v

# 暴露端口（如果需要）
# EXPOSE 8000

# 运行程序
CMD ["python", "run.py"]
