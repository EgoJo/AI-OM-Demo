# 快速开始指南

## 🚀 一键启动（推荐）

### 启动所有服务（FastAPI + ngrok）

```bash
./start_all.sh
```

启动后会自动显示：
- 📊 本地访问地址：http://localhost:8000
- 📱 移动端访问地址：https://xxxx.ngrok.io

### 停止服务

```bash
./stop_all.sh
```

## 📋 前提条件

### 1. 安装Python依赖

```bash
pip3 install -r requirements.txt
```

### 2. 配置ngrok（用于移动端访问，可选）

**首次使用需要：**

1. **注册ngrok账号**（免费）
   - 访问：https://dashboard.ngrok.com/signup

2. **获取authtoken**
   - 登录后访问：https://dashboard.ngrok.com/get-started/your-authtoken
   - 复制你的authtoken（格式：`2xxxxxxxxxxxxx...`）

3. **配置token**
   ```bash
   ./ngrok config add-authtoken YOUR_TOKEN
   ```

4. **下载ngrok**（如果还没有）
   ```bash
   # 自动下载（推荐）
   curl -L https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip -o ngrok.zip
   unzip ngrok.zip
   chmod +x ngrok
   rm ngrok.zip
   ```

**注意**：如果只需要本地访问，可以跳过ngrok配置，直接运行 `python3 start.py`

## 🎯 访问应用

### 本地访问

启动成功后，在浏览器中访问：

- **主界面**: http://localhost:8000
- **API文档**: http://localhost:8000/docs
- **健康检查**: http://localhost:8000/api/health

### 移动端访问

如果使用 `./start_all.sh` 启动，会自动显示ngrok访问地址。

在手机浏览器访问显示的ngrok地址即可使用！

## 🎨 功能演示

### 1. 查看仪表盘

1. 打开应用，默认显示"仪表盘"
2. 查看核心决策指标：
   - 总ROI
   - 总花费
   - 转化率
3. 查看活动表现排行
4. 使用快速操作按钮

### 2. 实时监测

1. 点击"实时监测"标签
2. 查看实时核心指标（每5秒自动更新）
3. 查看趋势图表（可切换展示/点击/花费/ROI）
4. 查看活动详细监测
5. 查看智能执行建议

### 3. 创建广告活动

1. 点击"活动管理"标签
2. 点击"+ 创建活动"按钮
3. 填写活动信息：
   - 活动名称
   - 选择平台（Meta/Google/TikTok）
   - 设置预算
   - （可选）目标受众JSON
4. 点击"创建"

### 4. 使用AI助手

1. 点击"AI助手"标签
2. 选择模式：
   - **对话助手**：直接与AI对话
   - **创建广告**：AI辅助创建广告活动
   - **数据分析**：AI分析广告表现
3. 输入问题或需求
4. 查看AI回复和建议

### 5. 复盘优化

1. 点击"复盘优化"标签
2. 查看核心洞察
3. 查看关键发现
4. 查看可执行优化建议
5. 查看快速迭代计划

## 📊 测试数据

系统启动时会自动创建测试数据：
- 3个活跃广告活动
- 3个平台连接（Meta、Google、TikTok）
- 模拟的表现数据

详细说明请查看 [TEST_DATA.md](./TEST_DATA.md)

## ⚠️ 注意事项

1. **MVP版本**：当前版本使用模拟数据，所有接口都是模拟实现
2. **无需API密钥**：AI功能使用规则引擎模拟，无需OpenAI API密钥
3. **数据不持久化**：重启服务后数据会重置（MVP特性）
4. **ngrok免费版**：每次启动URL会变化，有连接数限制

## ❓ 常见问题

### Q: 启动失败，提示模块未找到？
A: 请确保已安装所有依赖：`pip3 install -r requirements.txt`

### Q: 端口8000已被占用？
A: 运行 `./stop_all.sh` 停止现有服务，或修改端口号

### Q: 前端页面无法加载？
A: 确保 `frontend` 目录存在且包含 `index.html`、`styles.css`、`app.js` 文件

### Q: 手机无法访问？
A: 
1. 确保使用 `./start_all.sh` 启动
2. 检查ngrok是否正常运行
3. 查看启动脚本显示的ngrok URL
4. 详细排查请查看 [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)

### Q: 趋势图显示不正常？
A: 强制刷新浏览器（Ctrl+Shift+R 或 Cmd+Shift+R）

### Q: AI助手没有响应？
A: MVP版本使用模拟AI，响应基于关键词匹配。确保问题中包含相关关键词（如"广告"、"活动"、"优化"等）

## 🛑 停止服务

```bash
./stop_all.sh
```

或手动停止：
```bash
kill $(cat server.pid)
kill $(cat ngrok.pid)
```

## 📚 更多文档

- [README.md](./README.md) - 完整功能说明
- [FEATURES.md](./FEATURES.md) - 详细功能说明
- [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 故障排除指南
- [CASE_STUDY.md](./CASE_STUDY.md) - 使用案例
