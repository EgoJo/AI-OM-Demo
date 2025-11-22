"""
广告活动管理路由
"""
from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime, timedelta
import uuid
import random

from app.models import Campaign, CampaignCreate, CampaignUpdate, CampaignStatus, PerformanceData

router = APIRouter()

# 模拟数据库存储
campaigns_db: List[Campaign] = []

def generate_performance_data(campaign: Campaign) -> dict:
    """生成模拟的表现数据"""
    # 根据活动状态和预算生成不同的数据
    base_impressions = int(campaign.budget * 100) if campaign.status == CampaignStatus.ACTIVE else 0
    base_clicks = int(base_impressions * 0.025)  # 2.5% CTR
    base_conversions = int(base_clicks * 0.032)  # 3.2% 转化率
    
    # 添加一些随机变化
    impressions = base_impressions + random.randint(-5000, 5000)
    clicks = base_clicks + random.randint(-50, 50)
    conversions = base_conversions + random.randint(-5, 5)
    
    spend = campaign.budget * 0.85  # 已花费85%预算
    cpc = spend / clicks if clicks > 0 else 0
    cpm = (spend / impressions * 1000) if impressions > 0 else 0
    revenue = conversions * 50  # 假设每次转化价值50美元
    roi = (revenue / spend) if spend > 0 else 0
    
    return {
        "impressions": max(0, impressions),
        "clicks": max(0, clicks),
        "ctr": round((clicks / impressions * 100) if impressions > 0 else 0, 2),
        "conversions": max(0, conversions),
        "conversion_rate": round((conversions / clicks * 100) if clicks > 0 else 0, 2),
        "spend": round(spend, 2),
        "cpc": round(cpc, 2),
        "cpm": round(cpm, 2),
        "roi": round(roi, 2),
        "revenue": round(revenue, 2),
        "date_range": {
            "start": (datetime.now() - timedelta(days=7)).isoformat(),
            "end": datetime.now().isoformat()
        }
    }

@router.get("/", response_model=List[Campaign])
async def get_campaigns():
    """获取所有广告活动"""
    # 为每个活动生成表现数据
    for campaign in campaigns_db:
        if not campaign.performance:
            campaign.performance = generate_performance_data(campaign)
    return campaigns_db

@router.get("/{campaign_id}", response_model=Campaign)
async def get_campaign(campaign_id: str):
    """获取单个广告活动"""
    campaign = next((c for c in campaigns_db if c.id == campaign_id), None)
    if not campaign:
        raise HTTPException(status_code=404, detail="广告活动不存在")
    
    # 生成表现数据
    if not campaign.performance:
        campaign.performance = generate_performance_data(campaign)
    
    return campaign

@router.get("/{campaign_id}/performance", response_model=PerformanceData)
async def get_campaign_performance(campaign_id: str):
    """获取广告活动表现数据"""
    campaign = next((c for c in campaigns_db if c.id == campaign_id), None)
    if not campaign:
        raise HTTPException(status_code=404, detail="广告活动不存在")
    
    # 生成或更新表现数据
    campaign.performance = generate_performance_data(campaign)
    
    return PerformanceData(
        campaign_id=campaign_id,
        **campaign.performance
    )

@router.get("/performance/summary")
async def get_performance_summary():
    """获取所有活动的表现汇总"""
    active_campaigns = [c for c in campaigns_db if c.status == CampaignStatus.ACTIVE]
    
    total_impressions = 0
    total_clicks = 0
    total_conversions = 0
    total_spend = 0
    total_revenue = 0
    
    for campaign in active_campaigns:
        if not campaign.performance:
            campaign.performance = generate_performance_data(campaign)
        
        perf = campaign.performance
        total_impressions += perf.get("impressions", 0)
        total_clicks += perf.get("clicks", 0)
        total_conversions += perf.get("conversions", 0)
        total_spend += perf.get("spend", 0)
        total_revenue += perf.get("revenue", 0)
    
    avg_ctr = (total_clicks / total_impressions * 100) if total_impressions > 0 else 0
    avg_conversion_rate = (total_conversions / total_clicks * 100) if total_clicks > 0 else 0
    avg_cpc = (total_spend / total_clicks) if total_clicks > 0 else 0
    overall_roi = (total_revenue / total_spend) if total_spend > 0 else 0
    
    return {
        "total_campaigns": len(active_campaigns),
        "total_impressions": total_impressions,
        "total_clicks": total_clicks,
        "total_conversions": total_conversions,
        "total_spend": round(total_spend, 2),
        "total_revenue": round(total_revenue, 2),
        "avg_ctr": round(avg_ctr, 2),
        "avg_conversion_rate": round(avg_conversion_rate, 2),
        "avg_cpc": round(avg_cpc, 2),
        "overall_roi": round(overall_roi, 2),
        "campaigns": [
            {
                "id": c.id,
                "name": c.name,
                "platform": c.platform.value,
                "performance": c.performance or generate_performance_data(c)
            }
            for c in active_campaigns
        ]
    }

@router.get("/performance/trends")
async def get_performance_trends():
    """获取表现趋势数据（用于图表）"""
    active_campaigns = [c for c in campaigns_db if c.status == CampaignStatus.ACTIVE]
    
    # 生成过去7天的趋势数据
    trends_data = {
        "date_range": {
            "start": (datetime.now() - timedelta(days=7)).isoformat(),
            "end": datetime.now().isoformat()
        },
        "daily_data": []
    }
    
    # 为每天生成数据
    base_impressions = 20000
    base_clicks = 500
    base_spend = 200
    base_conversions = 16
    
    for day in range(7, 0, -1):
        date = datetime.now() - timedelta(days=day)
        date_str = date.strftime("%Y-%m-%d")
        
        # 添加一些趋势变化（逐渐上升）
        day_factor = 1 + (7 - day) * 0.05  # 每天增长5%
        random_factor = 0.9 + random.random() * 0.2  # 随机波动±10%
        
        daily_impressions = int(base_impressions * day_factor * random_factor)
        daily_clicks = int(base_clicks * day_factor * random_factor)
        daily_spend = round(base_spend * day_factor * random_factor, 2)
        daily_conversions = int(base_conversions * day_factor * random_factor)
        
        daily_ctr = round((daily_clicks / daily_impressions * 100) if daily_impressions > 0 else 0, 2)
        daily_conversion_rate = round((daily_conversions / daily_clicks * 100) if daily_clicks > 0 else 0, 2)
        daily_cpc = round((daily_spend / daily_clicks) if daily_clicks > 0 else 0, 2)
        daily_revenue = round(daily_conversions * 50, 2)  # 每次转化50美元
        daily_roi = round((daily_revenue / daily_spend) if daily_spend > 0 else 0, 2)
        
        trends_data["daily_data"].append({
            "date": date_str,
            "impressions": daily_impressions,
            "clicks": daily_clicks,
            "ctr": daily_ctr,
            "conversions": daily_conversions,
            "conversion_rate": daily_conversion_rate,
            "spend": daily_spend,
            "cpc": daily_cpc,
            "revenue": daily_revenue,
            "roi": daily_roi
        })
    
    # 生成按活动分组的趋势数据
    campaign_trends = []
    for campaign in active_campaigns:
        if not campaign.performance:
            campaign.performance = generate_performance_data(campaign)
        
        perf = campaign.performance
        base_imp = perf.get("impressions", 0) // 7
        base_clk = perf.get("clicks", 0) // 7
        base_sp = perf.get("spend", 0) / 7
        
        campaign_daily = []
        for day in range(7, 0, -1):
            date = datetime.now() - timedelta(days=day)
            day_factor = 1 + (7 - day) * 0.05
            random_factor = 0.9 + random.random() * 0.2
            
            campaign_daily.append({
                "date": date.strftime("%Y-%m-%d"),
                "impressions": int(base_imp * day_factor * random_factor),
                "clicks": int(base_clk * day_factor * random_factor),
                "spend": round(base_sp * day_factor * random_factor, 2),
                "ctr": round((base_clk * day_factor * random_factor) / (base_imp * day_factor * random_factor) * 100, 2) if base_imp > 0 else 0
            })
        
        campaign_trends.append({
            "campaign_id": campaign.id,
            "campaign_name": campaign.name,
            "platform": campaign.platform.value,
            "daily_data": campaign_daily
        })
    
    trends_data["campaign_trends"] = campaign_trends
    
    return trends_data

@router.post("/", response_model=Campaign)
async def create_campaign(campaign: CampaignCreate):
    """创建广告活动"""
    new_campaign = Campaign(
        id=str(uuid.uuid4()),
        name=campaign.name,
        platform=campaign.platform,
        budget=campaign.budget,
        target_audience=campaign.target_audience,
        ad_creative=campaign.ad_creative,
        status=CampaignStatus.DRAFT,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )
    campaigns_db.append(new_campaign)
    return new_campaign

@router.put("/{campaign_id}", response_model=Campaign)
async def update_campaign(campaign_id: str, campaign_update: CampaignUpdate):
    """更新广告活动"""
    campaign = next((c for c in campaigns_db if c.id == campaign_id), None)
    if not campaign:
        raise HTTPException(status_code=404, detail="广告活动不存在")
    
    update_data = campaign_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(campaign, key, value)
    campaign.updated_at = datetime.now()
    
    return campaign

@router.delete("/{campaign_id}")
async def delete_campaign(campaign_id: str):
    """删除广告活动"""
    global campaigns_db
    campaign = next((c for c in campaigns_db if c.id == campaign_id), None)
    if not campaign:
        raise HTTPException(status_code=404, detail="广告活动不存在")
    
    campaigns_db = [c for c in campaigns_db if c.id != campaign_id]
    return {"message": "广告活动已删除"}

@router.post("/{campaign_id}/activate")
async def activate_campaign(campaign_id: str):
    """激活广告活动"""
    campaign = next((c for c in campaigns_db if c.id == campaign_id), None)
    if not campaign:
        raise HTTPException(status_code=404, detail="广告活动不存在")
    
    campaign.status = CampaignStatus.ACTIVE
    campaign.updated_at = datetime.now()
    # 激活时生成初始表现数据
    campaign.performance = generate_performance_data(campaign)
    return campaign

@router.post("/{campaign_id}/pause")
async def pause_campaign(campaign_id: str):
    """暂停广告活动"""
    campaign = next((c for c in campaigns_db if c.id == campaign_id), None)
    if not campaign:
        raise HTTPException(status_code=404, detail="广告活动不存在")
    
    campaign.status = CampaignStatus.PAUSED
    campaign.updated_at = datetime.now()
    return campaign
