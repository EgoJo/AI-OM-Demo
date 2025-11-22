"""
AI助手路由
"""
from fastapi import APIRouter, HTTPException
from app.models import AIRequest, AIResponse
from app.services.ai_service import AIService

router = APIRouter()
ai_service = AIService()

@router.post("/chat", response_model=AIResponse)
async def chat_with_ai(request: AIRequest):
    """与AI助手对话"""
    try:
        response = await ai_service.process_query(request.query, request.context)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI处理错误: {str(e)}")

@router.post("/suggest-campaign")
async def suggest_campaign(request: AIRequest):
    """AI建议广告活动"""
    try:
        suggestions = await ai_service.suggest_campaign(request.query, request.context)
        return suggestions
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI建议错误: {str(e)}")

@router.post("/optimize-campaign/{campaign_id}")
async def optimize_campaign(campaign_id: str, request: AIRequest):
    """AI优化广告活动"""
    try:
        optimization = await ai_service.optimize_campaign(campaign_id, request.query)
        return optimization
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI优化错误: {str(e)}")

@router.post("/analyze-performance")
async def analyze_performance(request: AIRequest):
    """AI分析广告表现"""
    try:
        analysis = await ai_service.analyze_performance(request.query, request.context)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI分析错误: {str(e)}")

