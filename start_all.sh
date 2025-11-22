#!/bin/bash
# 一键启动脚本 - 启动FastAPI服务和ngrok

echo "🚀 启动AI智能广告投放助手..."
echo ""

# 检查ngrok是否安装
if [ ! -f "./ngrok" ] && ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok未安装"
    echo ""
    echo "请先安装ngrok："
    echo "  1. 访问: https://ngrok.com/download"
    echo "  2. 下载macOS版本"
    echo "  3. 解压到当前目录: unzip ~/Downloads/ngrok.zip"
    echo "  4. 配置token: ./ngrok config add-authtoken YOUR_TOKEN"
    exit 1
fi

# 检查ngrok token是否配置
if [ -f "./ngrok" ]; then
    NGROK_CMD="./ngrok"
else
    NGROK_CMD="ngrok"
fi

# 检查服务是否已经在运行
if lsof -i :8000 | grep -q LISTEN; then
    echo "⚠️  端口8000已被占用"
    echo "   正在停止现有服务..."
    pkill -f "uvicorn.*8000" 2>/dev/null
    sleep 2
fi

# 启动FastAPI服务
echo "📦 启动FastAPI服务..."
python3 start.py > server.log 2>&1 &
SERVER_PID=$!

# 等待服务启动
echo "⏳ 等待服务启动..."
sleep 3

# 检查服务是否启动成功
if ! curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
    echo "❌ 服务启动失败，请检查server.log"
    kill $SERVER_PID 2>/dev/null
    exit 1
fi

echo "✅ FastAPI服务已启动 (PID: $SERVER_PID)"
echo ""

# 启动ngrok
echo "🌐 启动ngrok内网穿透..."
$NGROK_CMD http 8000 --log=stdout > ngrok.log 2>&1 &
NGROK_PID=$!

# 等待ngrok启动
echo "⏳ 等待ngrok启动..."
sleep 5

# 获取ngrok URL
NGROK_URL=""
MAX_RETRIES=20
RETRY=0

echo "   正在获取ngrok访问地址..."

while [ $RETRY -lt $MAX_RETRIES ]; do
    NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    tunnels = data.get('tunnels', [])
    if tunnels:
        for t in tunnels:
            url = t.get('public_url', '')
            if url and ('https://' in url or 'http://' in url):
                print(url)
                break
except Exception as e:
    pass
" 2>/dev/null)
    
    if [ -n "$NGROK_URL" ] && [ "$NGROK_URL" != "None" ] && [ -n "$(echo $NGROK_URL | grep -E 'https?://')" ]; then
        break
    fi
    
    RETRY=$((RETRY + 1))
    sleep 1
    if [ $((RETRY % 3)) -eq 0 ]; then
        echo -n "."
    fi
done
echo ""

# 保存PID到文件
echo $SERVER_PID > server.pid
echo $NGROK_PID > ngrok.pid

# 显示启动信息
echo ""
echo "=========================================="
echo "✅ 启动完成！"
echo "=========================================="
echo ""
echo "📊 本地访问:"
echo "   http://localhost:8000"
echo ""
# 如果第一次获取失败，再尝试一次
if [ -z "$NGROK_URL" ] || [ "$NGROK_URL" == "None" ]; then
    sleep 2
    NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    tunnels = data.get('tunnels', [])
    if tunnels:
        for t in tunnels:
            url = t.get('public_url', '')
            if url and ('https://' in url or 'http://' in url):
                print(url)
                break
except:
    pass
" 2>/dev/null)
fi

if [ -n "$NGROK_URL" ] && [ "$NGROK_URL" != "None" ] && [ -n "$(echo $NGROK_URL | grep -E 'https?://')" ]; then
    echo "📱 手机端访问地址:"
    echo "   $NGROK_URL"
    echo ""
    echo "💡 在手机浏览器访问上面的地址即可使用！"
    echo ""
    # 保存到文件
    echo "$NGROK_URL" > mobile_url.txt
    echo "💾 已保存到: mobile_url.txt"
else
    echo "⚠️  无法获取ngrok URL，请检查："
    echo "   1. 查看ngrok日志: tail -f ngrok.log"
    echo "   2. 手动查看: curl http://localhost:4040/api/tunnels | python3 -m json.tool"
    echo "   3. 等待几秒后运行: ./get_mobile_url.sh"
fi
echo ""
echo "📝 日志文件:"
echo "   服务日志: server.log"
echo "   ngrok日志: ngrok.log"
echo ""
echo "🛑 停止服务:"
echo "   ./stop_all.sh"
echo "   或运行: kill \$(cat server.pid) && kill \$(cat ngrok.pid)"
echo ""
echo "=========================================="
echo ""

# 保持脚本运行（可选）
# 如果希望脚本保持运行，取消下面的注释
# wait

