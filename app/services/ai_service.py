"""
AI服务 - 使用LangChain处理AI请求
"""
import os
from typing import Dict, Any, Optional, List
from app.models import AIResponse

# 尝试导入LangChain，如果失败则使用简化版本
try:
    from langchain.llms.base import LLM
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    LANGCHAIN_AVAILABLE = True
    LLM_BASE = LLM
except ImportError:
    # 如果LangChain不可用，使用简化实现
    LANGCHAIN_AVAILABLE = False
    LLM_BASE = object
    print("警告: LangChain未安装，使用简化AI实现")

class MockLLM(LLM_BASE):
    """模拟LLM（用于MVP，避免API调用）"""
    
    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        """模拟LLM响应"""
        # 简单的规则引擎模拟AI响应
        prompt_lower = prompt.lower()
        
        if "广告" in prompt_lower or "campaign" in prompt_lower:
            if "建议" in prompt_lower or "建议" in prompt_lower:
                return """基于您的需求，我建议：

1. **目标受众定位**：
   - 年龄：25-45岁
   - 兴趣：科技、生活方式
   - 地理位置：主要城市

2. **预算分配**：
   - 建议每日预算：$50-100
   - 测试期：7-14天
   - 优化周期：每周

3. **广告创意**：
   - 使用视频广告（转化率通常更高）
   - A/B测试至少3个版本
   - 强调产品独特价值主张

4. **投放策略**：
   - 选择Meta平台（覆盖面广）
   - 使用自动出价
   - 设置转化目标为购买"""
            
            elif "优化" in prompt_lower or "optimize" in prompt_lower:
                return """广告活动优化建议：

1. **出价策略**：从手动出价切换到自动出价，可提高20-30%的转化率
2. **受众细分**：将大受众拆分为3-5个更精准的细分，每个细分单独优化
3. **创意轮换**：每3-5天更新广告创意，保持新鲜度
4. **时段优化**：分析数据，在转化率高的时段增加预算
5. **关键词优化**（Google）：暂停低转化关键词，增加高转化关键词预算"""
            
            elif "分析" in prompt_lower or "analyze" in prompt_lower:
                return """广告表现分析：

**整体表现**：
- 点击率（CTR）：2.5%（行业平均：1.5%）
- 转化率：3.2%（行业平均：2.0%）
- 每次点击成本（CPC）：$0.85
- 投资回报率（ROI）：3.5:1

**优势**：
✅ CTR高于行业平均，说明创意吸引人
✅ 转化率表现优秀
✅ ROI为正，广告盈利

**改进建议**：
⚠️ CPC可以进一步优化，尝试调整出价策略
⚠️ 可以测试更多受众细分
⚠️ 考虑增加预算以扩大规模"""
        
        # 默认响应
        return f"""我理解您的需求：{prompt}

作为AI广告投放助手，我可以帮助您：
1. 创建和优化广告活动
2. 分析广告表现数据
3. 提供投放策略建议
4. 进行竞品分析

请告诉我您具体需要什么帮助？"""

    if LANGCHAIN_AVAILABLE:
        @property
        def _llm_type(self) -> str:
            return "mock"

class AIService:
    """AI服务类"""
    
    def __init__(self):
        # 使用模拟LLM（MVP阶段）
        self.llm = MockLLM()
        if LANGCHAIN_AVAILABLE:
            self._setup_chains()
    
    def _setup_chains(self):
        """设置LangChain链"""
        if not LANGCHAIN_AVAILABLE:
            return
        # 通用对话链
        self.chat_template = PromptTemplate(
            input_variables=["query", "context"],
            template="""你是一个专业的AI广告投放助手。用户问题：{query}
            
上下文信息：{context}

请提供专业、详细的回答。"""
        )
        
        self.chat_chain = LLMChain(llm=self.llm, prompt=self.chat_template)
    
    async def process_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> AIResponse:
        """处理用户查询"""
        context_str = str(context) if context else "无"
        
        if LANGCHAIN_AVAILABLE and hasattr(self, 'chat_chain'):
            response_text = self.chat_chain.run(query=query, context=context_str)
        else:
            # 直接使用LLM
            prompt = f"""你是一个专业的AI广告投放助手。用户问题：{query}
            
上下文信息：{context_str}

请提供专业、详细的回答。"""
            response_text = self.llm._call(prompt)
        
        # 提取建议（简单实现）
        suggestions = self._extract_suggestions(response_text)
        
        return AIResponse(
            answer=response_text,
            suggestions=suggestions,
            data={"query": query, "context": context}
        )
    
    async def suggest_campaign(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """建议广告活动"""
        suggestion_prompt = f"""基于以下信息，提供详细的广告活动建议：
用户需求：{query}
上下文：{context or '无'}

请提供包括目标受众、预算、创意、投放策略的完整建议。"""
        
        response = self.llm._call(suggestion_prompt)
        
        return {
            "suggestions": response,
            "query": query,
            "context": context
        }
    
    async def optimize_campaign(self, campaign_id: str, query: str) -> Dict[str, Any]:
        """优化广告活动"""
        optimization_prompt = f"""为广告活动 {campaign_id} 提供优化建议。
用户问题：{query}

请提供具体的优化方案。"""
        
        response = self.llm._call(optimization_prompt)
        
        return {
            "campaign_id": campaign_id,
            "optimization": response,
            "query": query
        }
    
    async def analyze_performance(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """分析广告表现"""
        analysis_prompt = f"""分析广告表现数据。
用户问题：{query}
数据上下文：{context or '无'}

请提供详细的分析报告。"""
        
        response = self.llm._call(analysis_prompt)
        
        return {
            "analysis": response,
            "query": query,
            "context": context
        }
    
    def _extract_suggestions(self, text: str) -> List[str]:
        """从文本中提取建议（简单实现）"""
        suggestions = []
        lines = text.split('\n')
        for line in lines:
            if line.strip().startswith(('1.', '2.', '3.', '4.', '5.', '-', '•', '✅', '⚠️')):
                suggestions.append(line.strip())
        return suggestions[:5]  # 最多返回5条建议

