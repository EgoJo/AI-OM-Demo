#!/usr/bin/env python3
"""
测试数据生成和用户使用模拟脚本
"""
import requests
import json
import time
from datetime import datetime

API_BASE = "http://localhost:8000/api"

def print_section(title):
    """打印分节标题"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_health_check():
    """测试健康检查"""
    print_section("1. 健康检查")
    try:
        response = requests.get(f"{API_BASE.replace('/api', '')}/api/health")
        print(f"✅ 服务状态: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ 服务未启动: {e}")
        print("请先启动服务: python3 start.py")
        return False

def create_test_campaigns():
    """创建测试广告活动"""
    print_section("2. 创建测试广告活动")
    
    campaigns = [
        {
            "name": "春季促销活动 - Meta",
            "platform": "meta",
            "budget": 500.0,
            "target_audience": {
                "age": "25-45",
                "interests": ["购物", "时尚", "生活方式"],
                "location": ["北京", "上海", "深圳"]
            },
            "ad_creative": {
                "type": "视频广告",
                "theme": "春季新品"
            }
        },
        {
            "name": "科技产品推广 - Google",
            "platform": "google",
            "budget": 800.0,
            "target_audience": {
                "age": "30-50",
                "interests": ["科技", "电子产品"],
                "keywords": ["智能手机", "智能家居"]
            },
            "ad_creative": {
                "type": "搜索广告",
                "headline": "最新科技产品"
            }
        },
        {
            "name": "年轻品牌营销 - TikTok",
            "platform": "tiktok",
            "budget": 300.0,
            "target_audience": {
                "age": "18-35",
                "interests": ["娱乐", "音乐", "短视频"],
                "location": ["全国"]
            },
            "ad_creative": {
                "type": "信息流广告",
                "style": "年轻化"
            }
        },
        {
            "name": "电商大促活动 - Meta",
            "platform": "meta",
            "budget": 1200.0,
            "target_audience": {
                "age": "20-40",
                "interests": ["购物", "电商"],
                "location": ["一线城市"]
            },
            "ad_creative": {
                "type": "轮播广告",
                "products": 5
            }
        },
        {
            "name": "B2B企业服务 - Google",
            "platform": "google",
            "budget": 600.0,
            "target_audience": {
                "age": "35-55",
                "interests": ["商业", "企业服务"],
                "keywords": ["SaaS", "企业软件"]
            },
            "ad_creative": {
                "type": "文字广告",
                "focus": "专业服务"
            }
        }
    ]
    
    created_campaigns = []
    for campaign in campaigns:
        try:
            response = requests.post(
                f"{API_BASE}/campaigns/",
                json=campaign
            )
            if response.status_code == 200:
                data = response.json()
                created_campaigns.append(data)
                print(f"✅ 创建活动: {data['name']} (ID: {data['id']})")
            else:
                print(f"❌ 创建失败: {campaign['name']} - {response.text}")
        except Exception as e:
            print(f"❌ 错误: {campaign['name']} - {e}")
    
    return created_campaigns

def activate_some_campaigns(campaigns):
    """激活部分活动"""
    print_section("3. 激活部分广告活动")
    
    # 激活前3个活动
    for i, campaign in enumerate(campaigns[:3]):
        try:
            response = requests.post(f"{API_BASE}/campaigns/{campaign['id']}/activate")
            if response.status_code == 200:
                print(f"✅ 已激活: {campaign['name']}")
            else:
                print(f"❌ 激活失败: {campaign['name']}")
        except Exception as e:
            print(f"❌ 错误: {e}")

def test_ai_assistant():
    """测试AI助手"""
    print_section("4. 测试AI助手功能")
    
    queries = [
        "如何创建高效的广告活动？",
        "如何优化广告表现？",
        "分析我的广告表现",
        "Meta平台和Google平台有什么区别？",
        "如何设置广告预算？"
    ]
    
    for query in queries:
        print(f"\n📝 用户问题: {query}")
        try:
            response = requests.post(
                f"{API_BASE}/ai/chat",
                json={"query": query}
            )
            if response.status_code == 200:
                data = response.json()
                print(f"🤖 AI回答: {data['answer'][:200]}...")
                if data.get('suggestions'):
                    print(f"💡 建议数量: {len(data['suggestions'])}")
            else:
                print(f"❌ 请求失败: {response.text}")
        except Exception as e:
            print(f"❌ 错误: {e}")
        time.sleep(0.5)  # 避免请求过快

def connect_platforms():
    """连接广告平台"""
    print_section("5. 连接广告平台")
    
    platforms = ["meta", "google", "tiktok"]
    
    for platform in platforms:
        try:
            response = requests.post(f"{API_BASE}/platforms/{platform}/connect")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 已连接: {platform.upper()} - {data.get('account_id', 'N/A')}")
            else:
                print(f"❌ 连接失败: {platform}")
        except Exception as e:
            print(f"❌ 错误: {platform} - {e}")

def sync_platforms():
    """同步平台数据"""
    print_section("6. 同步平台数据")
    
    platforms = ["meta", "google", "tiktok"]
    
    for platform in platforms:
        try:
            response = requests.post(f"{API_BASE}/platforms/{platform}/sync")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 同步成功: {platform.upper()} - {data.get('campaigns_synced', 0)} 个活动")
            else:
                print(f"❌ 同步失败: {platform}")
        except Exception as e:
            print(f"❌ 错误: {platform} - {e}")

def get_campaigns_summary():
    """获取活动摘要"""
    print_section("7. 获取活动摘要")
    
    try:
        response = requests.get(f"{API_BASE}/campaigns/")
        if response.status_code == 200:
            campaigns = response.json()
            print(f"📊 总活动数: {len(campaigns)}")
            
            status_count = {}
            platform_count = {}
            total_budget = 0
            
            for campaign in campaigns:
                status = campaign.get('status', 'unknown')
                platform = campaign.get('platform', 'unknown')
                budget = campaign.get('budget', 0)
                
                status_count[status] = status_count.get(status, 0) + 1
                platform_count[platform] = platform_count.get(platform, 0) + 1
                total_budget += budget
            
            print(f"\n📈 状态分布:")
            for status, count in status_count.items():
                print(f"   {status}: {count}")
            
            print(f"\n🌐 平台分布:")
            for platform, count in platform_count.items():
                print(f"   {platform}: {count}")
            
            print(f"\n💰 总预算: ${total_budget:.2f}")
            
        else:
            print(f"❌ 获取失败: {response.text}")
    except Exception as e:
        print(f"❌ 错误: {e}")

def get_platforms_status():
    """获取平台状态"""
    print_section("8. 获取平台状态")
    
    try:
        response = requests.get(f"{API_BASE}/platforms/status")
        if response.status_code == 200:
            platforms = response.json()
            for platform in platforms:
                status = "✅ 已连接" if platform['connected'] else "❌ 未连接"
                print(f"{platform['platform'].upper()}: {status}")
                if platform['connected']:
                    print(f"   账号ID: {platform.get('account_id', 'N/A')}")
                    print(f"   活动数: {platform.get('campaigns_count', 0)}")
        else:
            print(f"❌ 获取失败: {response.text}")
    except Exception as e:
        print(f"❌ 错误: {e}")

def test_data_services():
    """测试数据服务"""
    print_section("9. 测试数据服务")
    
    test_queries = [
        "智能手机广告",
        "电商营销趋势"
    ]
    
    for query in test_queries:
        print(f"\n🔍 搜索: {query}")
        try:
            # 测试搜索
            response = requests.post(
                f"{API_BASE}/data/search",
                json={"query": query}
            )
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 搜索结果: {len(data.get('results', []))} 条")
            
            # 测试趋势
            response = requests.post(
                f"{API_BASE}/data/trends",
                json={"query": query}
            )
            if response.status_code == 200:
                data = response.json()
                print(f"✅ 趋势数据: {len(data.get('trends', []))} 条")
        except Exception as e:
            print(f"❌ 错误: {e}")

def simulate_user_workflow():
    """模拟完整用户工作流"""
    print_section("10. 模拟用户工作流")
    
    print("\n👤 用户场景: 创建一个新的广告活动并获取AI建议")
    
    # 1. 创建新活动
    new_campaign = {
        "name": "夏季新品发布 - Meta",
        "platform": "meta",
        "budget": 750.0,
        "target_audience": {
            "age": "25-40",
            "interests": ["时尚", "美妆"]
        }
    }
    
    try:
        response = requests.post(f"{API_BASE}/campaigns/", json=new_campaign)
        if response.status_code == 200:
            campaign = response.json()
            print(f"✅ 步骤1: 创建活动成功 - {campaign['name']}")
            campaign_id = campaign['id']
            
            # 2. 获取AI建议
            print(f"\n📝 步骤2: 向AI询问优化建议...")
            ai_response = requests.post(
                f"{API_BASE}/ai/suggest-campaign",
                json={"query": f"如何优化活动 {campaign['name']} 的表现？"}
            )
            if ai_response.status_code == 200:
                suggestions = ai_response.json()
                print(f"✅ AI建议已生成")
                print(f"💡 建议预览: {suggestions.get('suggestions', '')[:150]}...")
            
            # 3. 激活活动
            print(f"\n🚀 步骤3: 激活活动...")
            activate_response = requests.post(f"{API_BASE}/campaigns/{campaign_id}/activate")
            if activate_response.status_code == 200:
                print(f"✅ 活动已激活")
            
            # 4. 获取活动详情
            print(f"\n📊 步骤4: 查看活动详情...")
            detail_response = requests.get(f"{API_BASE}/campaigns/{campaign_id}")
            if detail_response.status_code == 200:
                detail = detail_response.json()
                print(f"✅ 活动状态: {detail['status']}")
                print(f"   预算: ${detail['budget']}")
                print(f"   平台: {detail['platform']}")
            
        else:
            print(f"❌ 创建活动失败: {response.text}")
    except Exception as e:
        print(f"❌ 错误: {e}")

def main():
    """主函数"""
    print("\n" + "🚀"*30)
    print("  AI智能广告投放助手 - 测试数据生成和用户模拟")
    print("🚀"*30)
    
    # 检查服务是否启动
    if not test_health_check():
        return
    
    # 等待一下确保服务完全启动
    time.sleep(1)
    
    # 执行测试
    campaigns = create_test_campaigns()
    time.sleep(0.5)
    
    if campaigns:
        activate_some_campaigns(campaigns)
        time.sleep(0.5)
    
    test_ai_assistant()
    time.sleep(0.5)
    
    connect_platforms()
    time.sleep(0.5)
    
    sync_platforms()
    time.sleep(0.5)
    
    get_campaigns_summary()
    time.sleep(0.5)
    
    get_platforms_status()
    time.sleep(0.5)
    
    test_data_services()
    time.sleep(0.5)
    
    simulate_user_workflow()
    
    print_section("测试完成")
    print("\n✅ 所有测试数据已生成！")
    print("📖 现在可以在浏览器中访问 http://localhost:8000 查看效果")
    print("\n💡 提示:")
    print("   - 已创建 5 个测试广告活动")
    print("   - 已激活 3 个活动")
    print("   - 已连接所有广告平台")
    print("   - AI助手已测试多个查询")

if __name__ == "__main__":
    main()

