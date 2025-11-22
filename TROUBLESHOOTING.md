# 故障排除指南

## 📱 手机访问问题

### 问题1: 连接超时

**症状**：手机访问 `http://192.168.1.43:8000` 显示连接超时

**解决方案（按优先级）**：

#### 方案A: 使用ngrok（推荐，最简单）

1. **确保ngrok已安装和配置**
   ```bash
   # 检查ngrok
   ./ngrok version
   
   # 如果未配置token，运行：
   ./ngrok config add-authtoken YOUR_TOKEN
   ```

2. **使用一键启动脚本**
   ```bash
   ./start_all.sh
   ```
   脚本会自动启动ngrok并显示访问链接

3. **在手机访问显示的ngrok地址**

**优势**：
- ✅ 不需要修改路由器设置
- ✅ 不需要在同一WiFi网络
- ✅ 可以在任何地方访问（4G、其他WiFi都可以）

#### 方案B: 关闭路由器AP隔离

1. **登录路由器管理界面**
   - 通常地址：`192.168.1.1` 或 `192.168.0.1`
   - 查看路由器背面标签，有管理地址和账号密码

2. **找到AP隔离设置**
   - 通常在"无线设置"或"高级设置"中
   - 名称可能是："AP隔离"、"客户端隔离"、"Station Isolation"

3. **关闭AP隔离**
   - 取消勾选或选择"关闭"
   - 保存设置并重启路由器

4. **重新尝试访问**
   - 在手机访问：`http://192.168.1.43:8000`

#### 方案C: 使用手机热点

1. **开启手机热点**
2. **电脑连接到手机热点**
3. **查看电脑的新IP地址**
   ```bash
   ifconfig | grep "inet " | grep -v 127.0.0.1
   ```
4. **在手机浏览器访问新IP**

### 问题2: 无法获取ngrok URL

**症状**：启动脚本显示"无法获取ngrok URL"

**解决方案**：

1. **检查ngrok是否运行**
   ```bash
   ps aux | grep ngrok
   ```

2. **查看ngrok日志**
   ```bash
   tail -f ngrok.log
   ```

3. **手动查看ngrok状态**
   ```bash
   curl -s http://localhost:4040/api/tunnels | python3 -m json.tool
   ```

4. **检查ngrok token**
   - 确保token已正确配置
   - 如果token过期，重新配置

### 问题3: 手机和电脑不在同一WiFi

**症状**：手机无法访问电脑IP

**解决方案**：

1. **确认WiFi网络**
   - 在手机上：设置 > WiFi，查看当前连接的WiFi名称
   - 在电脑上：系统设置 > 网络，查看当前连接的WiFi名称
   - **必须完全相同**！

2. **如果不同，让手机连接到电脑的WiFi**

3. **或者使用ngrok**（不需要同一WiFi）

## 🖥️ 服务启动问题

### 问题1: 端口被占用

**症状**：启动失败，提示端口8000已被占用

**解决方案**：

```bash
# 停止所有服务
./stop_all.sh

# 或手动停止
pkill -f "uvicorn.*8000"
pkill -f "ngrok.*8000"

# 检查端口
lsof -i :8000
```

### 问题2: 模块未找到

**症状**：`ModuleNotFoundError: No module named 'xxx'`

**解决方案**：

```bash
# 安装所有依赖
pip3 install -r requirements.txt

# 如果还有问题，逐个安装
pip3 install fastapi uvicorn pydantic
```

### 问题3: 服务启动失败

**症状**：服务启动后立即退出

**解决方案**：

1. **查看日志**
   ```bash
   tail -f server.log
   ```

2. **检查Python版本**
   ```bash
   python3 --version
   # 需要Python 3.8+
   ```

3. **检查文件完整性**
   ```bash
   ls -la app/main.py
   ls -la frontend/index.html
   ```

## 🌐 前端问题

### 问题1: 页面样式错乱

**症状**：页面显示不正常，样式丢失

**解决方案**：

1. **强制刷新浏览器**
   - Windows/Linux: Ctrl+Shift+R
   - Mac: Cmd+Shift+R

2. **检查文件路径**
   - 确保CSS和JS文件路径正确（`/static/styles.css`）
   - 检查浏览器控制台错误

3. **清除浏览器缓存**

### 问题2: 趋势图显示不正常

**症状**：趋势图只显示点，没有曲线

**解决方案**：

1. **强制刷新浏览器**（Ctrl+Shift+R 或 Cmd+Shift+R）
2. **检查浏览器控制台**是否有JavaScript错误
3. **检查数据**：确保API返回了正确的数据

### 问题3: 数据不显示

**症状**：页面显示"暂无数据"或空白

**解决方案**：

1. **检查API是否正常**
   ```bash
   curl http://localhost:8000/api/campaigns/
   ```

2. **检查浏览器控制台**是否有API错误

3. **检查API地址**
   - 如果通过ngrok访问，确保前端使用正确的API地址
   - 前端会自动检测ngrok域名

4. **重新加载数据**
   - 刷新页面
   - 或切换到其他标签再切回来

## 🤖 AI助手问题

### 问题1: AI助手无响应

**症状**：发送消息后没有回复

**解决方案**：

1. **检查API是否正常**
   ```bash
   curl -X POST http://localhost:8000/api/ai/chat \
     -H "Content-Type: application/json" \
     -d '{"query":"你好","context":{}}'
   ```

2. **检查浏览器控制台**是否有错误

3. **确保问题包含关键词**
   - MVP版本使用关键词匹配
   - 确保问题中包含相关关键词（如"广告"、"活动"、"优化"等）

### 问题2: AI回复不相关

**症状**：AI回复与问题不相关

**解决方案**：

- 这是MVP版本的正常行为
- 当前使用规则引擎模拟AI
- 未来版本会集成真实LLM

## 📊 数据问题

### 问题1: 没有测试数据

**症状**：启动后没有活动数据

**解决方案**：

1. **检查启动日志**
   ```bash
   tail -20 server.log
   ```
   应该看到"✅ 已创建 X 个测试活动"

2. **手动创建测试数据**
   ```bash
   python3 create_test_data.py
   ```

3. **或通过API创建**
   ```bash
   python3 test_data.py
   ```

### 问题2: 数据不更新

**症状**：数据一直不变

**解决方案**：

- 这是MVP版本的正常行为
- 数据是模拟生成的，不会自动变化
- 可以手动创建新活动或修改现有活动

## 🔧 其他问题

### 问题1: ngrok token格式错误

**症状**：`ERROR: The authtoken you specified does not look like a proper ngrok authtoken`

**解决方案**：

1. **获取正确的token**
   - 访问：https://dashboard.ngrok.com/get-started/your-authtoken
   - 确保复制完整的token（通常以`2`开头）

2. **重新配置**
   ```bash
   ./ngrok config add-authtoken YOUR_CORRECT_TOKEN
   ```

### 问题2: 服务频繁重启

**症状**：服务启动后频繁重启

**解决方案**：

1. **检查代码错误**
   ```bash
   tail -f server.log
   ```

2. **关闭自动重载**
   - 修改 `start.py`，将 `reload=True` 改为 `reload=False`

### 问题3: 日志文件过大

**症状**：日志文件占用大量空间

**解决方案**：

```bash
# 清空日志文件
> server.log
> ngrok.log
```

## 📞 获取帮助

如果以上方法都无法解决问题：

1. **查看详细日志**
   ```bash
   tail -50 server.log
   tail -50 ngrok.log
   ```

2. **检查系统资源**
   ```bash
   # 检查内存和CPU
   top
   
   # 检查磁盘空间
   df -h
   ```

3. **查看API文档**
   - 访问：http://localhost:8000/docs
   - 测试各个API端点

4. **检查网络连接**
   ```bash
   # 测试本地连接
   curl http://localhost:8000/api/health
   
   # 测试ngrok（如果使用）
   curl http://localhost:4040/api/tunnels
   ```

## 💡 预防措施

1. **定期更新依赖**
   ```bash
   pip3 install -r requirements.txt --upgrade
   ```

2. **保持日志文件大小**
   - 定期清理或轮转日志文件

3. **备份配置**
   - 保存ngrok token
   - 备份重要配置

4. **监控服务状态**
   - 定期检查服务是否运行
   - 监控端口占用情况
