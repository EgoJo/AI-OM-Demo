#!/bin/bash

# AI智能广告投放助手启动脚本

echo "🚀 启动AI智能广告投放助手..."

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到Python3，请先安装Python"
    exit 1
fi

# 检查依赖是否安装
if ! python3 -c "import fastapi" &> /dev/null; then
    echo "📦 正在安装依赖..."
    pip3 install -r requirements.txt
fi

# 启动服务
echo "✅ 启动服务在 http://localhost:8000"
echo "📖 API文档: http://localhost:8000/docs"
echo ""
python3 -m app.main

