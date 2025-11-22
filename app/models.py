"""
数据模型定义
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class Platform(str, Enum):
    """广告平台枚举"""
    META = "meta"
    GOOGLE = "google"
    TIKTOK = "tiktok"

class CampaignStatus(str, Enum):
    """广告活动状态"""
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"

class Campaign(BaseModel):
    """广告活动模型"""
    id: Optional[str] = None
    name: str
    platform: Platform
    budget: float = Field(gt=0, description="预算（美元）")
    target_audience: Dict[str, Any] = Field(default_factory=dict)
    ad_creative: Dict[str, Any] = Field(default_factory=dict)
    status: CampaignStatus = CampaignStatus.DRAFT
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    # 新增：表现数据
    performance: Optional[Dict[str, Any]] = Field(default_factory=dict)

class CampaignCreate(BaseModel):
    """创建广告活动请求"""
    name: str
    platform: Platform
    budget: float
    target_audience: Dict[str, Any] = Field(default_factory=dict)
    ad_creative: Dict[str, Any] = Field(default_factory=dict)

class CampaignUpdate(BaseModel):
    """更新广告活动请求"""
    name: Optional[str] = None
    budget: Optional[float] = None
    target_audience: Optional[Dict[str, Any]] = None
    ad_creative: Optional[Dict[str, Any]] = None
    status: Optional[CampaignStatus] = None

class AIRequest(BaseModel):
    """AI助手请求"""
    query: str
    context: Optional[Dict[str, Any]] = None

class AIResponse(BaseModel):
    """AI助手响应"""
    answer: str
    suggestions: Optional[List[str]] = None
    data: Optional[Dict[str, Any]] = None

class PlatformStatus(BaseModel):
    """平台状态"""
    platform: Platform
    connected: bool
    account_id: Optional[str] = None
    campaigns_count: int = 0

class DataRequest(BaseModel):
    """数据获取请求"""
    query: str
    source: Optional[str] = None  # 数据源类型

class PerformanceData(BaseModel):
    """广告表现数据"""
    campaign_id: str
    impressions: int = 0
    clicks: int = 0
    ctr: float = 0.0  # 点击率
    conversions: int = 0
    conversion_rate: float = 0.0  # 转化率
    spend: float = 0.0  # 花费
    cpc: float = 0.0  # 每次点击成本
    cpm: float = 0.0  # 千次展示成本
    roi: float = 0.0  # 投资回报率
    revenue: float = 0.0  # 收入
    date_range: Optional[Dict[str, str]] = None
