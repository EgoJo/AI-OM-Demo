"""
AI智能广告投放助手 - 主应用入口
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
from pathlib import Path

from app.routers import campaigns, ai_agent, platforms, data

app = FastAPI(
    title="AI智能广告投放助手",
    description="AI驱动的智能广告投放管理系统MVP",
    version="1.0.0"
)

# 启动时初始化测试数据
@app.on_event("startup")
async def startup_event():
    """启动时初始化测试数据"""
    from app.routers.campaigns import campaigns_db
    from app.services.platform_service import PlatformService
    from app.models import Campaign, Platform, CampaignStatus
    from datetime import datetime, timedelta
    import uuid
    
    # 如果已有数据，不重复创建
    if len(campaigns_db) > 0:
        return
    
    print("🚀 初始化测试数据...")
    
    # 创建测试活动
    test_campaigns_data = [
        {
            "name": "春季促销活动 - Meta",
            "platform": Platform.META,
            "budget": 500.0,
            "target_audience": {"age": "25-45", "interests": ["购物", "时尚"]},
            "ad_creative": {"type": "视频广告", "theme": "春季新品"},
            "status": CampaignStatus.ACTIVE
        },
        {
            "name": "科技产品推广 - Google",
            "platform": Platform.GOOGLE,
            "budget": 800.0,
            "target_audience": {"age": "30-50", "interests": ["科技", "电子产品"]},
            "ad_creative": {"type": "搜索广告", "headline": "最新科技产品"},
            "status": CampaignStatus.ACTIVE
        },
        {
            "name": "年轻品牌营销 - TikTok",
            "platform": Platform.TIKTOK,
            "budget": 300.0,
            "target_audience": {"age": "18-35", "interests": ["娱乐", "音乐"]},
            "ad_creative": {"type": "信息流广告", "style": "年轻化"},
            "status": CampaignStatus.ACTIVE
        },
        {
            "name": "电商大促活动 - Meta",
            "platform": Platform.META,
            "budget": 1200.0,
            "target_audience": {"age": "20-40", "interests": ["购物", "电商"]},
            "ad_creative": {"type": "轮播广告", "products": 5},
            "status": CampaignStatus.DRAFT
        },
        {
            "name": "B2B企业服务 - Google",
            "platform": Platform.GOOGLE,
            "budget": 600.0,
            "target_audience": {"age": "35-55", "interests": ["商业", "企业服务"]},
            "ad_creative": {"type": "文字广告", "focus": "专业服务"},
            "status": CampaignStatus.PAUSED
        }
    ]
    
    for camp_data in test_campaigns_data:
        campaign = Campaign(
            id=str(uuid.uuid4()),
            name=camp_data["name"],
            platform=camp_data["platform"],
            budget=camp_data["budget"],
            target_audience=camp_data["target_audience"],
            ad_creative=camp_data["ad_creative"],
            status=camp_data["status"],
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        campaigns_db.append(campaign)
    
    # 为活跃活动生成表现数据
    from app.routers.campaigns import generate_performance_data
    for campaign in campaigns_db:
        if campaign.status == CampaignStatus.ACTIVE:
            campaign.performance = generate_performance_data(campaign)
    
    # 连接平台
    platform_service = PlatformService()
    for platform in [Platform.META, Platform.GOOGLE, Platform.TIKTOK]:
        platform_service.connect_platform(platform)
        platform_service.sync_platform(platform)
    
    print(f"✅ 已创建 {len(campaigns_db)} 个测试活动，已连接所有平台")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(campaigns.router, prefix="/api/campaigns", tags=["广告活动"])
app.include_router(ai_agent.router, prefix="/api/ai", tags=["AI助手"])
app.include_router(platforms.router, prefix="/api/platforms", tags=["广告平台"])
app.include_router(data.router, prefix="/api/data", tags=["数据获取"])

# 静态文件服务
static_path = Path(__file__).parent.parent / "frontend"
if static_path.exists():
    app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """返回前端页面"""
    frontend_path = Path(__file__).parent.parent / "frontend" / "index.html"
    if frontend_path.exists():
        return frontend_path.read_text(encoding="utf-8")
    return """
    <html>
        <head><title>AI智能广告投放助手</title></head>
        <body>
            <h1>AI智能广告投放助手</h1>
            <p>API服务已启动，请访问前端页面</p>
            <p><a href="/docs">API文档</a></p>
        </body>
    </html>
    """

@app.get("/api/health")
async def health_check():
    """健康检查"""
    return {"status": "ok", "message": "AI智能广告投放助手运行正常"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

