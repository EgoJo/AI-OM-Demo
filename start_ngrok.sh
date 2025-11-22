#!/bin/bash
# 快速启动ngrok脚本（如果已安装）

if [ -f "./ngrok" ]; then
    echo "🌐 启动ngrok..."
    echo "   服务地址: http://localhost:8000"
    echo "   按 Ctrl+C 停止ngrok"
    echo ""
    ./ngrok http 8000
elif command -v ngrok &> /dev/null; then
    echo "🌐 启动ngrok..."
    echo "   服务地址: http://localhost:8000"
    echo "   按 Ctrl+C 停止ngrok"
    echo ""
    ngrok http 8000
else
    echo "❌ ngrok未安装"
    echo ""
    echo "请运行安装脚本："
    echo "   ./setup_ngrok.sh"
    echo ""
    echo "或者手动下载："
    echo "   1. 访问: https://ngrok.com/download"
    echo "   2. 选择 macOS 版本下载"
    echo "   3. 解压到当前目录"
    echo "   4. 运行: ./ngrok http 8000"
fi

