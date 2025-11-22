"""
广告平台路由
"""
from fastapi import APIRouter
from typing import List
from app.models import Platform, PlatformStatus
from app.services.platform_service import PlatformService

router = APIRouter()
platform_service = PlatformService()

@router.get("/status", response_model=List[PlatformStatus])
async def get_platforms_status():
    """获取所有平台状态"""
    return platform_service.get_all_platforms_status()

@router.get("/{platform}/status", response_model=PlatformStatus)
async def get_platform_status(platform: Platform):
    """获取单个平台状态"""
    return platform_service.get_platform_status(platform)

@router.post("/{platform}/connect")
async def connect_platform(platform: Platform):
    """连接广告平台（模拟）"""
    return platform_service.connect_platform(platform)

@router.post("/{platform}/disconnect")
async def disconnect_platform(platform: Platform):
    """断开广告平台连接"""
    return platform_service.disconnect_platform(platform)

@router.get("/{platform}/campaigns")
async def get_platform_campaigns(platform: Platform):
    """获取平台上的广告活动（模拟）"""
    return platform_service.get_platform_campaigns(platform)

@router.post("/{platform}/sync")
async def sync_platform(platform: Platform):
    """同步平台数据（模拟）"""
    return platform_service.sync_platform(platform)

