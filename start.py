#!/usr/bin/env python3
"""
快速启动脚本
"""
import uvicorn
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("🚀 启动AI智能广告投放助手...")
    print("📖 访问地址: http://localhost:8000")
    print("📚 API文档: http://localhost:8000/docs")
    print("按 Ctrl+C 停止服务\n")
    
    # 检查ngrok是否运行，如果运行则显示手机端链接
    import subprocess
    import time
    import json
    
    def get_ngrok_url():
        """获取ngrok访问地址"""
        try:
            import urllib.request
            response = urllib.request.urlopen('http://localhost:4040/api/tunnels', timeout=2)
            data = json.loads(response.read().decode())
            tunnels = data.get('tunnels', [])
            if tunnels:
                for t in tunnels:
                    url = t.get('public_url', '')
                    if url:
                        return url
        except:
            pass
        return None
    
    # 等待一下让ngrok启动
    time.sleep(2)
    ngrok_url = get_ngrok_url()
    if ngrok_url:
        print("=" * 60)
        print("📱 手机端访问地址:")
        print(f"   {ngrok_url}")
        print("=" * 60)
        print("")
        # 保存到文件
        try:
            with open('mobile_url.txt', 'w') as f:
                f.write(ngrok_url)
        except:
            pass
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

