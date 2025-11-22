# AI智能广告投放助手 MVP

一个基于AI的智能广告投放管理系统，支持Meta、Google、TikTok等主流广告平台。

## ✨ 功能特性

### 🎯 核心功能
- **广告活动管理**：创建、编辑、激活、暂停广告活动，支持多平台
- **AI智能助手**：智能对话、创建建议、数据分析、优化方案
- **实时监测**：动态展示广告表现数据，提供智能执行建议
- **复盘优化**：深度分析广告表现，提供可执行的优化建议和迭代计划
- **数据仪表盘**：决策导向的仪表盘，突出关键指标和活动排行

### 📊 数据可视化
- **趋势图表**：展示量、点击量、花费、ROI等指标的趋势分析
- **实时指标**：动态更新的核心指标卡片
- **活动排行**：按ROI排序的活动表现排行
- **详细监测**：每个活动的详细表现数据

### 📱 移动端支持
- **响应式设计**：完美适配手机、平板、桌面
- **移动端优化**：触摸友好的交互，优化的布局和字体
- **ngrok集成**：一键启动，自动获取移动端访问链接

## 🚀 快速开始

### 一键启动（推荐）

```bash
# 启动所有服务（FastAPI + ngrok）
./start_all.sh
```

启动后会自动显示：
- 📊 本地访问地址：http://localhost:8000
- 📱 移动端访问地址：https://xxxx.ngrok.io

### 停止服务

```bash
./stop_all.sh
```

### 详细启动指南

查看 [QUICK_START.md](./QUICK_START.md) 获取详细的启动说明和故障排除指南。

## 🛠️ 技术栈

### 后端
- **FastAPI**：现代化的Python Web框架
- **LangChain**：AI Agent框架（MVP版本使用模拟实现）
- **Pydantic**：数据验证和序列化
- **Uvicorn**：ASGI服务器

### 前端
- **原生HTML/CSS/JavaScript**：无需构建工具，直接运行
- **响应式设计**：移动端优先，完美适配各种屏幕
- **SVG图表**：轻量级趋势图表实现

### 部署
- **ngrok**：内网穿透，支持移动端访问
- **一键启动脚本**：自动化部署和启动

## 📁 项目结构

```
AI OM Demo/
├── app/                    # 后端应用
│   ├── main.py            # 主应用入口
│   ├── models.py          # 数据模型
│   ├── routers/           # API路由
│   │   ├── campaigns.py   # 广告活动路由
│   │   ├── ai_agent.py    # AI助手路由
│   │   ├── platforms.py   # 广告平台路由
│   │   └── data.py        # 数据获取路由
│   └── services/          # 业务逻辑服务
│       ├── ai_service.py  # AI服务
│       ├── platform_service.py  # 平台服务
│       └── data_service.py # 数据服务
├── frontend/              # 前端文件
│   ├── index.html        # 主页面
│   ├── styles.css        # 样式文件
│   └── app.js           # 前端逻辑
├── start_all.sh          # 一键启动脚本
├── stop_all.sh           # 一键停止脚本
├── requirements.txt      # Python依赖
└── README.md            # 项目说明
```

## 🎨 界面功能

### 1. 数据仪表盘
- **核心决策指标**：总ROI、总花费、转化率（大卡片展示）
- **关键指标网格**：总展示、总点击、总转化、平均CPC
- **活动表现排行**：按ROI排序的TOP 5活动
- **快速操作**：一键跳转到监测、创建、复盘等功能

### 2. 实时监测
- **实时核心指标**：6个关键指标卡片，带实时更新动画
- **趋势图表**：支持切换展示/点击/花费/ROI，SVG动态渲染
- **活动详细监测**：每个活动的ROI、CTR、花费
- **智能执行建议**：基于数据自动生成，标注优先级（高/中/低）

### 3. 复盘优化
- **核心洞察**：4个关键洞察卡片（最佳表现、总投入、平均ROI、需要优化）
- **关键发现**：基于数据分析的发现点
- **可执行优化建议**：每个建议包含标题、预期影响、详细描述、分步骤执行指南
- **快速迭代计划**：4步迭代计划，包含时间线

### 4. AI智能助手
- **对话助手**：与AI智能对话，快速问题按钮
- **创建广告**：AI辅助创建广告活动，三步流程引导
- **数据分析**：AI分析广告表现数据，提供智能建议

### 5. 活动管理
- **活动列表**：查看所有活动，支持筛选（全部/活跃/已暂停/草稿）
- **活动操作**：创建、编辑、激活、暂停、删除
- **活动详情**：查看活动信息和表现数据

## 📡 API端点

### 广告活动
- `GET /api/campaigns/` - 获取所有活动
- `POST /api/campaigns/` - 创建活动
- `GET /api/campaigns/{id}` - 获取单个活动
- `PUT /api/campaigns/{id}` - 更新活动
- `DELETE /api/campaigns/{id}` - 删除活动
- `POST /api/campaigns/{id}/activate` - 激活活动
- `POST /api/campaigns/{id}/pause` - 暂停活动
- `GET /api/campaigns/performance/summary` - 获取表现汇总
- `GET /api/campaigns/{id}/performance` - 获取单个活动表现
- `GET /api/campaigns/performance/trends` - 获取趋势数据

### AI助手
- `POST /api/ai/chat` - AI对话
- `POST /api/ai/suggest-campaign` - 活动建议
- `POST /api/ai/optimize-campaign/{id}` - 优化活动
- `POST /api/ai/analyze-performance` - 表现分析

### 广告平台
- `GET /api/platforms/status` - 获取所有平台状态
- `GET /api/platforms/{platform}/status` - 获取单个平台状态
- `POST /api/platforms/{platform}/connect` - 连接平台
- `POST /api/platforms/{platform}/disconnect` - 断开平台
- `GET /api/platforms/{platform}/campaigns` - 获取平台活动
- `POST /api/platforms/{platform}/sync` - 同步平台数据

### 数据获取
- `POST /api/data/search` - 搜索数据
- `POST /api/data/trends` - 获取趋势
- `POST /api/data/competitor-analysis` - 竞品分析

## 📱 移动端访问

### 使用ngrok（推荐）

1. **一键启动**：运行 `./start_all.sh`，会自动启动ngrok并显示访问链接
2. **手动启动**：查看 [QUICK_START.md](./QUICK_START.md) 了解详细步骤

### 移动端特性

- ✅ 响应式布局，自动适配手机屏幕
- ✅ 触摸友好的按钮和交互
- ✅ 移动端菜单（汉堡菜单）
- ✅ 优化的字体大小和间距
- ✅ 流畅的动画和过渡效果

## 🎯 MVP说明

这是一个最小可行产品（MVP），具有以下特点：

1. **模拟接口**：广告平台接口均为模拟实现，避免账号和授权问题
2. **模拟AI**：使用规则引擎模拟AI响应，无需API密钥
3. **简化功能**：专注于核心功能，复杂功能后续迭代
4. **快速部署**：无需复杂配置，即可运行
5. **完整体验**：包含完整的用户流程和交互体验

## 📚 文档索引

- [QUICK_START.md](./QUICK_START.md) - 快速启动指南（包含ngrok配置）
- [FEATURES.md](./FEATURES.md) - 详细功能说明
- [AGENT_IMPLEMENTATION.md](./AGENT_IMPLEMENTATION.md) - AI Agent实现说明
- [CASE_STUDY.md](./CASE_STUDY.md) - 使用案例和场景演示
- [TREND_DATA.md](./TREND_DATA.md) - 趋势数据API说明
- [TEST_DATA.md](./TEST_DATA.md) - 测试数据说明

## 🔧 开发说明

### 添加新的AI功能

在 `app/services/ai_service.py` 中的 `MockLLM` 类中添加新的响应逻辑。

### 添加新的广告平台

1. 在 `app/models.py` 的 `Platform` 枚举中添加新平台
2. 在 `app/services/platform_service.py` 中添加平台逻辑

### 自定义前端样式

修改 `frontend/styles.css` 文件。

### 添加新的API端点

在 `app/routers/` 目录下创建新的路由文件，并在 `app/main.py` 中注册。

## 🚀 后续优化方向

- [ ] 集成真实的OpenAI API或其他LLM
- [ ] 实现真实的广告平台API集成
- [ ] 添加数据库持久化
- [ ] 实现用户认证和权限管理
- [ ] 添加更多数据可视化图表
- [ ] 实现实时数据更新（WebSocket）
- [ ] 添加更多AI功能（A/B测试建议、预算优化等）
- [ ] 支持多语言
- [ ] 添加数据导出功能

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📞 支持

如有问题，请查看：
- [QUICK_START.md](./QUICK_START.md) - 启动和配置问题
- [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - 故障排除指南
