#!/bin/bash
# 使用ngrok启动服务的脚本

echo "🔍 检查ngrok是否安装..."
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok未安装"
    echo ""
    echo "请选择安装方式："
    echo "1. 使用Homebrew安装（推荐）: brew install ngrok"
    echo "2. 手动下载: https://ngrok.com/download"
    echo ""
    echo "或者使用其他内网穿透工具"
    exit 1
fi

echo "✅ ngrok已安装"
echo ""
echo "🚀 启动服务..."
echo ""

# 在后台启动FastAPI服务
python3 start.py > server.log 2>&1 &
SERVER_PID=$!

# 等待服务启动
sleep 3

# 启动ngrok
echo "🌐 启动ngrok内网穿透..."
ngrok http 8000

# 当ngrok退出时，停止服务
kill $SERVER_PID 2>/dev/null

