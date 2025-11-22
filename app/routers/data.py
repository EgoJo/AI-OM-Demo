"""
数据获取路由
"""
from fastapi import APIRouter, HTTPException
from app.models import DataRequest
from app.services.data_service import DataService

router = APIRouter()
data_service = DataService()

@router.post("/search")
async def search_data(request: DataRequest):
    """搜索数据"""
    try:
        results = await data_service.search_data(request.query, request.source)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"数据搜索错误: {str(e)}")

@router.post("/trends")
async def get_trends(request: DataRequest):
    """获取趋势数据"""
    try:
        trends = await data_service.get_trends(request.query)
        return trends
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取趋势错误: {str(e)}")

@router.post("/competitor-analysis")
async def competitor_analysis(request: DataRequest):
    """竞品分析"""
    try:
        analysis = await data_service.analyze_competitors(request.query)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"竞品分析错误: {str(e)}")

