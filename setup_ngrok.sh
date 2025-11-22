#!/bin/bash
# ngrok安装和启动脚本

echo "🚀 设置ngrok..."

# 检查是否已安装
if command -v ngrok &> /dev/null; then
    echo "✅ ngrok已安装"
    ngrok version
else
    echo "📥 下载ngrok..."
    
    # 检测系统架构
    ARCH=$(uname -m)
    if [ "$ARCH" = "arm64" ]; then
        NGROK_URL="https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-arm64.zip"
    else
        NGROK_URL="https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip"
    fi
    
    # 下载到当前目录
    curl -L -o ngrok.zip "$NGROK_URL"
    
    if [ $? -eq 0 ]; then
        echo "✅ 下载完成"
        echo "📦 解压ngrok..."
        unzip -q ngrok.zip
        chmod +x ngrok
        rm ngrok.zip
        echo "✅ ngrok安装完成！"
    else
        echo "❌ 下载失败，请手动下载："
        echo "   访问: https://ngrok.com/download"
        echo "   选择 macOS 版本下载"
        exit 1
    fi
fi

echo ""
echo "🌐 启动ngrok..."
echo "   服务地址: http://localhost:8000"
echo "   按 Ctrl+C 停止ngrok"
echo ""

# 启动ngrok
./ngrok http 8000

