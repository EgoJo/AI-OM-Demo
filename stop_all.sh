#!/bin/bash
# 停止所有服务

echo "🛑 停止服务..."

# 停止FastAPI服务
if [ -f "server.pid" ]; then
    SERVER_PID=$(cat server.pid)
    if ps -p $SERVER_PID > /dev/null 2>&1; then
        kill $SERVER_PID 2>/dev/null
        echo "✅ 已停止FastAPI服务 (PID: $SERVER_PID)"
    fi
    rm server.pid
fi

# 停止ngrok
if [ -f "ngrok.pid" ]; then
    NGROK_PID=$(cat ngrok.pid)
    if ps -p $NGROK_PID > /dev/null 2>&1; then
        kill $NGROK_PID 2>/dev/null
        echo "✅ 已停止ngrok (PID: $NGROK_PID)"
    fi
    rm ngrok.pid
fi

# 清理进程
pkill -f "uvicorn.*8000" 2>/dev/null
pkill -f "ngrok.*8000" 2>/dev/null

echo "✅ 所有服务已停止"

