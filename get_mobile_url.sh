#!/bin/bash
# 获取手机端访问地址的便捷脚本

echo "📱 获取手机端访问地址..."
echo ""

NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | python3 -c "
import sys, json
try:
    data = json.load(sys.stdin)
    tunnels = data.get('tunnels', [])
    if tunnels:
        for t in tunnels:
            url = t.get('public_url', '')
            if url:
                print(url)
                break
except:
    pass
" 2>/dev/null)

if [ -n "$NGROK_URL" ]; then
    echo "=========================================="
    echo "📱 手机端访问地址："
    echo "=========================================="
    echo ""
    echo "   $NGROK_URL"
    echo ""
    echo "=========================================="
    echo "💡 在手机浏览器访问上面的地址即可使用！"
    echo "=========================================="
    echo ""
    # 保存到文件
    echo "$NGROK_URL" > mobile_url.txt
    echo "💾 已保存到: mobile_url.txt"
else
    echo "❌ 无法获取ngrok URL"
    echo ""
    echo "可能的原因："
    echo "1. ngrok未运行 - 运行 ./start_all.sh 启动"
    echo "2. ngrok正在启动中 - 等待几秒后重试"
    echo ""
    echo "检查ngrok状态："
    echo "  ps aux | grep ngrok"
    echo "  tail -f ngrok.log"
fi

