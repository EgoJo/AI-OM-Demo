#!/usr/bin/env python3
"""
直接创建测试数据（不依赖HTTP服务）
"""
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

from app.routers.campaigns import campaigns_db
from app.services.platform_service import PlatformService
from app.models import Campaign, Platform, CampaignStatus
from datetime import datetime
import uuid

def create_test_data():
    """创建测试数据"""
    print("🚀 开始创建测试数据...\n")
    
    # 清空现有数据
    campaigns_db.clear()
    
    # 创建测试活动
    test_campaigns = [
        {
            "name": "春季促销活动 - Meta",
            "platform": Platform.META,
            "budget": 500.0,
            "target_audience": {
                "age": "25-45",
                "interests": ["购物", "时尚", "生活方式"],
                "location": ["北京", "上海", "深圳"]
            },
            "ad_creative": {
                "type": "视频广告",
                "theme": "春季新品"
            },
            "status": CampaignStatus.ACTIVE
        },
        {
            "name": "科技产品推广 - Google",
            "platform": Platform.GOOGLE,
            "budget": 800.0,
            "target_audience": {
                "age": "30-50",
                "interests": ["科技", "电子产品"],
                "keywords": ["智能手机", "智能家居"]
            },
            "ad_creative": {
                "type": "搜索广告",
                "headline": "最新科技产品"
            },
            "status": CampaignStatus.ACTIVE
        },
        {
            "name": "年轻品牌营销 - TikTok",
            "platform": Platform.TIKTOK,
            "budget": 300.0,
            "target_audience": {
                "age": "18-35",
                "interests": ["娱乐", "音乐", "短视频"],
                "location": ["全国"]
            },
            "ad_creative": {
                "type": "信息流广告",
                "style": "年轻化"
            },
            "status": CampaignStatus.ACTIVE
        },
        {
            "name": "电商大促活动 - Meta",
            "platform": Platform.META,
            "budget": 1200.0,
            "target_audience": {
                "age": "20-40",
                "interests": ["购物", "电商"],
                "location": ["一线城市"]
            },
            "ad_creative": {
                "type": "轮播广告",
                "products": 5
            },
            "status": CampaignStatus.DRAFT
        },
        {
            "name": "B2B企业服务 - Google",
            "platform": Platform.GOOGLE,
            "budget": 600.0,
            "target_audience": {
                "age": "35-55",
                "interests": ["商业", "企业服务"],
                "keywords": ["SaaS", "企业软件"]
            },
            "ad_creative": {
                "type": "文字广告",
                "focus": "专业服务"
            },
            "status": CampaignStatus.PAUSED
        },
        {
            "name": "夏季新品发布 - Meta",
            "platform": Platform.META,
            "budget": 750.0,
            "target_audience": {
                "age": "25-40",
                "interests": ["时尚", "美妆"]
            },
            "ad_creative": {
                "type": "图片广告",
                "season": "夏季"
            },
            "status": CampaignStatus.DRAFT
        }
    ]
    
    print("📝 创建广告活动:")
    for i, camp_data in enumerate(test_campaigns, 1):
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
        status_emoji = "✅" if campaign.status == CampaignStatus.ACTIVE else "📝" if campaign.status == CampaignStatus.DRAFT else "⏸️"
        print(f"  {i}. {status_emoji} {campaign.name}")
        print(f"     平台: {campaign.platform.value.upper()}, 预算: ${campaign.budget}, 状态: {campaign.status.value}")
    
    # 连接平台
    print("\n🌐 连接广告平台:")
    platform_service = PlatformService()
    
    for platform in [Platform.META, Platform.GOOGLE, Platform.TIKTOK]:
        result = platform_service.connect_platform(platform)
        print(f"  ✅ {platform.value.upper()}: {result['account_id']}")
    
    # 同步平台数据
    print("\n🔄 同步平台数据:")
    for platform in [Platform.META, Platform.GOOGLE, Platform.TIKTOK]:
        result = platform_service.sync_platform(platform)
        print(f"  ✅ {platform.value.upper()}: {result['campaigns_synced']} 个活动")
    
    # 统计信息
    print("\n📊 数据统计:")
    total_campaigns = len(campaigns_db)
    active_campaigns = len([c for c in campaigns_db if c.status == CampaignStatus.ACTIVE])
    total_budget = sum(c.budget for c in campaigns_db)
    
    platform_count = {}
    for campaign in campaigns_db:
        platform_count[campaign.platform] = platform_count.get(campaign.platform, 0) + 1
    
    print(f"  总活动数: {total_campaigns}")
    print(f"  活跃活动: {active_campaigns}")
    print(f"  总预算: ${total_budget:.2f}")
    print(f"  平台分布:")
    for platform, count in platform_count.items():
        print(f"    - {platform.value.upper()}: {count} 个活动")
    
    print("\n✅ 测试数据创建完成！")
    print("\n💡 提示:")
    print("  1. 启动服务: python3 start.py")
    print("  2. 访问 http://localhost:8000 查看效果")
    print("  3. 数据已预加载，可以直接使用")
    
    return campaigns_db

if __name__ == "__main__":
    create_test_data()

