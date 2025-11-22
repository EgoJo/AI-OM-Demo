# 📚 文档索引

本文档提供了项目中所有文档的索引和说明。

## 🚀 快速开始

### 主要文档
- **[README.md](./README.md)** - 项目总览和完整功能说明
- **[QUICKSTART.md](./QUICKSTART.md)** - 快速开始指南（**主要启动文档**）

### 启动和部署
- **[start_all.sh](./start_all.sh)** - 一键启动脚本（FastAPI + ngrok）
- **[stop_all.sh](./stop_all.sh)** - 一键停止脚本
- **[INSTALL_NGROK.md](./INSTALL_NGROK.md)** - ngrok安装指南
- **[GET_TOKEN.md](./GET_TOKEN.md)** - ngrok token获取指南

## 📱 移动端访问

- **[MOBILE_ACCESS.md](./MOBILE_ACCESS.md)** - 手机浏览器访问指南
- **[NGROK_GUIDE.md](./NGROK_GUIDE.md)** - ngrok使用指南
- **[START_NGROK.md](./START_NGROK.md)** - ngrok启动步骤

## 🔧 故障排除

- **[TROUBLESHOOTING.md](./TROUBLESHOOTING.md)** - 完整故障排除指南（**主要故障排除文档**）
  - 手机访问问题
  - 服务启动问题
  - 前端问题
  - AI助手问题
  - 数据问题

## 📊 功能说明

- **[FEATURES.md](./FEATURES.md)** - 详细功能说明
- **[AGENT_IMPLEMENTATION.md](./AGENT_IMPLEMENTATION.md)** - AI Agent实现说明
- **[CASE_STUDY.md](./CASE_STUDY.md)** - 使用案例和场景演示

## 📈 数据相关

- **[TEST_DATA.md](./TEST_DATA.md)** - 测试数据说明
- **[TREND_DATA.md](./TREND_DATA.md)** - 趋势数据API说明

## 🎯 使用场景

### 场景1：创建广告活动
1. 查看 [QUICKSTART.md](./QUICKSTART.md) 了解基本操作
2. 使用AI助手创建活动（推荐）
3. 或手动创建活动

### 场景2：监测广告效果
1. 进入"实时监测"页面
2. 查看实时指标和趋势图表
3. 查看智能执行建议

### 场景3：复盘优化
1. 进入"复盘优化"页面
2. 查看核心洞察和关键发现
3. 执行优化建议

## 🔍 按问题查找

### 启动问题
- 无法启动服务 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 服务启动问题
- 端口被占用 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 服务启动问题
- 依赖安装失败 → [QUICKSTART.md](./QUICKSTART.md) - 前提条件

### 移动端访问问题
- 手机无法访问 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 手机访问问题
- 连接超时 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 手机访问问题
- ngrok配置 → [GET_TOKEN.md](./GET_TOKEN.md)

### 功能问题
- 趋势图显示问题 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 前端问题
- 数据不显示 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 数据问题
- AI助手无响应 → [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - AI助手问题

## 📖 API文档

访问 http://localhost:8000/docs 查看完整的API文档（Swagger UI）

## 🛠️ 开发文档

### 代码结构
- 查看 [README.md](./README.md) 中的"项目结构"部分

### 添加新功能
- 查看 [README.md](./README.md) 中的"开发说明"部分

### AI Agent实现
- 查看 [AGENT_IMPLEMENTATION.md](./AGENT_IMPLEMENTATION.md)

## 📝 文档结构说明

### 核心文档（必读）
1. **README.md** - 项目总览
2. **QUICKSTART.md** - 快速开始（主要启动文档）
3. **TROUBLESHOOTING.md** - 故障排除（主要故障排除文档）

### 专题文档（按需查看）
- **FEATURES.md** - 功能详情
- **AGENT_IMPLEMENTATION.md** - AI实现
- **CASE_STUDY.md** - 使用案例
- **TEST_DATA.md** - 测试数据
- **TREND_DATA.md** - 趋势数据

### 配置文档（首次使用）
- **INSTALL_NGROK.md** - ngrok安装
- **GET_TOKEN.md** - token获取
- **MOBILE_ACCESS.md** - 移动端访问

## 💡 最佳实践

### 开发环境
1. 使用 `./start_all.sh` 启动开发环境
2. 查看 `server.log` 和 `ngrok.log` 了解运行状态
3. 使用 `./stop_all.sh` 停止服务

### 测试
1. 使用测试数据验证功能
2. 在移动端测试响应式设计
3. 测试所有AI助手模式

### 部署
1. 配置ngrok token
2. 使用一键启动脚本
3. 保存移动端访问链接

## 📞 获取帮助

1. **查看相关文档** - 根据问题类型查看对应文档
2. **检查日志文件** - server.log, ngrok.log
3. **查看API文档** - /docs
4. **检查浏览器控制台** - 前端问题

## 🔄 文档更新

所有文档已更新至最新状态，反映：
- ✅ 一键启动功能
- ✅ ngrok集成
- ✅ 最新UI功能
- ✅ 移动端优化
- ✅ 故障排除方案
