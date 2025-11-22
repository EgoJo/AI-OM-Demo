# 🌐 ngrok使用指南

## ✅ 安装完成

ngrok已经成功安装到项目目录！

## 🚀 启动ngrok

### 方法1: 使用启动脚本（推荐）
```bash
./start_ngrok.sh
```

### 方法2: 直接运行
```bash
./ngrok http 8000
```

## 📱 使用步骤

1. **启动ngrok**
   ```bash
   ./ngrok http 8000
   ```

2. **查看ngrok输出**
   ngrok会显示类似这样的信息：
   ```
   Session Status                online
   Account                       (Plan: Free)
   Version                       3.33.0
   Region                        United States (us)
   Forwarding                    https://xxxx-xx-xx-xx-xx.ngrok.io -> http://localhost:8000
   ```

3. **复制Forwarding地址**
   复制 `https://xxxx-xx-xx-xx-xx.ngrok.io` 这个地址

4. **在手机浏览器访问**
   直接在手机浏览器输入这个地址即可访问！

## ✨ 优势

- ✅ 不需要修改路由器设置
- ✅ 不需要在同一WiFi网络
- ✅ 可以在任何地方访问（4G、其他WiFi都可以）
- ✅ 设置简单，几分钟搞定

## ⚠️ 注意事项

1. **保持ngrok运行**
   - ngrok需要保持运行状态
   - 关闭终端窗口会停止ngrok
   - 建议在单独的终端窗口运行

2. **免费版限制**
   - 每次启动URL会变化
   - 有连接数限制
   - 对于测试使用完全足够

3. **服务必须运行**
   - 确保FastAPI服务正在运行（`python3 start.py`）
   - ngrok只是转发，不提供内容

## 🔧 停止ngrok

按 `Ctrl+C` 即可停止ngrok

## 📞 常见问题

### Q: ngrok显示的URL无法访问？
A: 检查FastAPI服务是否正在运行

### Q: 每次启动URL都不同？
A: 这是免费版的正常行为，每次启动会生成新的URL

### Q: 可以固定URL吗？
A: 免费版不支持，需要付费版

### Q: 如何查看ngrok的访问日志？
A: ngrok会显示所有访问请求的日志

## 🎯 快速开始

```bash
# 1. 确保服务运行
python3 start.py

# 2. 在新终端启动ngrok
./ngrok http 8000

# 3. 复制显示的URL到手机浏览器
```

完成！🎉

