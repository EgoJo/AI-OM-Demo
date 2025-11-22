"""
广告平台服务 - 模拟Meta、Google、TikTok API
"""
from typing import List, Dict, Any
from app.models import Platform, PlatformStatus

class PlatformService:
    """广告平台服务"""
    
    def __init__(self):
        # 模拟平台连接状态
        self.platform_status = {
            Platform.META: {
                "connected": False,
                "account_id": None,
                "campaigns_count": 0
            },
            Platform.GOOGLE: {
                "connected": False,
                "account_id": None,
                "campaigns_count": 0
            },
            Platform.TIKTOK: {
                "connected": False,
                "account_id": None,
                "campaigns_count": 0
            }
        }
    
    def get_all_platforms_status(self) -> List[PlatformStatus]:
        """获取所有平台状态"""
        return [
            PlatformStatus(
                platform=platform,
                connected=status["connected"],
                account_id=status["account_id"],
                campaigns_count=status["campaigns_count"]
            )
            for platform, status in self.platform_status.items()
        ]
    
    def get_platform_status(self, platform: Platform) -> PlatformStatus:
        """获取单个平台状态"""
        status = self.platform_status[platform]
        return PlatformStatus(
            platform=platform,
            connected=status["connected"],
            account_id=status["account_id"],
            campaigns_count=status["campaigns_count"]
        )
    
    def connect_platform(self, platform: Platform) -> Dict[str, Any]:
        """连接平台（模拟）"""
        import uuid
        self.platform_status[platform]["connected"] = True
        self.platform_status[platform]["account_id"] = f"{platform.value}_acc_{uuid.uuid4().hex[:8]}"
        
        return {
            "message": f"{platform.value}平台连接成功",
            "account_id": self.platform_status[platform]["account_id"],
            "connected": True
        }
    
    def disconnect_platform(self, platform: Platform) -> Dict[str, Any]:
        """断开平台连接"""
        self.platform_status[platform]["connected"] = False
        self.platform_status[platform]["account_id"] = None
        
        return {
            "message": f"{platform.value}平台已断开连接",
            "connected": False
        }
    
    def get_platform_campaigns(self, platform: Platform) -> List[Dict[str, Any]]:
        """获取平台上的广告活动（模拟）"""
        if not self.platform_status[platform]["connected"]:
            return []
        
        # 模拟返回一些广告活动
        mock_campaigns = [
            {
                "id": f"{platform.value}_campaign_1",
                "name": f"{platform.value}测试活动1",
                "status": "active",
                "budget": 100.0,
                "impressions": 10000,
                "clicks": 250,
                "ctr": 2.5,
                "spend": 85.0
            },
            {
                "id": f"{platform.value}_campaign_2",
                "name": f"{platform.value}测试活动2",
                "status": "paused",
                "budget": 200.0,
                "impressions": 20000,
                "clicks": 400,
                "ctr": 2.0,
                "spend": 160.0
            }
        ]
        
        return mock_campaigns
    
    def sync_platform(self, platform: Platform) -> Dict[str, Any]:
        """同步平台数据（模拟）"""
        if not self.platform_status[platform]["connected"]:
            return {
                "message": f"{platform.value}平台未连接",
                "success": False
            }
        
        # 模拟同步
        campaigns = self.get_platform_campaigns(platform)
        self.platform_status[platform]["campaigns_count"] = len(campaigns)
        
        return {
            "message": f"{platform.value}平台数据同步成功",
            "campaigns_synced": len(campaigns),
            "success": True
        }

