// API基础URL - 自动检测
const API_BASE = (() => {
    // 如果是通过ngrok访问，使用当前域名
    if (window.location.hostname.includes('ngrok') || window.location.hostname.includes('ngrok-free')) {
        return `${window.location.protocol}//${window.location.host}/api`;
    }
    // 否则使用localhost
    return 'http://localhost:8000/api';
})();

// 初始化
document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    loadDashboard();
    loadCampaigns();
    setupCreateCampaignForm();
    initTimeRangeSelector();
});

// 移动端菜单
function toggleMobileMenu() {
    const nav = document.getElementById('main-nav');
    nav.classList.toggle('mobile-open');
}

// 导航切换
function initNavigation() {
    const navButtons = document.querySelectorAll('.nav-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const tab = btn.dataset.tab;
            
            // 更新按钮状态
            navButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            // 更新内容显示
            tabContents.forEach(content => content.classList.remove('active'));
            const targetTab = document.getElementById(tab);
            if (targetTab) {
                targetTab.classList.add('active');
            }
            
            // 关闭移动端菜单
            document.getElementById('main-nav').classList.remove('mobile-open');
            
            // 加载对应数据
            if (tab === 'dashboard') loadDashboard();
            if (tab === 'monitor') loadMonitorData();
            if (tab === 'campaigns') loadCampaigns();
            if (tab === 'review') loadReviewData();
            if (tab === 'ai-assistant') {
                switchAIMode('chat');
            }
        });
    });
}

// 切换标签（用于快速操作）
function switchTab(tabName) {
    const btn = document.querySelector(`[data-tab="${tabName}"]`);
    if (btn) btn.click();
}

// 时间范围选择器
function initTimeRangeSelector() {
    const timeBtns = document.querySelectorAll('.time-btn');
    timeBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            timeBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const range = btn.dataset.range;
            loadDashboard(range);
        });
    });
}

// 加载仪表盘 - 决策导向
async function loadDashboard(range = '7') {
    try {
        const campaigns = await fetch(`${API_BASE}/campaigns/`).then(r => r.json());
        const summary = await fetch(`${API_BASE}/campaigns/performance/summary`).then(r => r.json());
        
        // 核心决策指标
        document.getElementById('total-roi').textContent = `${summary.overall_roi.toFixed(1)}x`;
        document.getElementById('roi-change').textContent = `+${((summary.overall_roi - 3.5) / 3.5 * 100).toFixed(1)}%`;
        document.getElementById('roi-change').className = 'metric-change positive';
        
        document.getElementById('total-spend').textContent = `$${formatNumber(summary.total_spend)}`;
        const budgetTotal = campaigns.reduce((sum, c) => sum + c.budget, 0);
        const spendPercent = (summary.total_spend / budgetTotal * 100).toFixed(1);
        document.getElementById('spend-change').textContent = `${spendPercent}% 预算`;
        
        document.getElementById('avg-conversion-rate').textContent = `${summary.avg_conversion_rate.toFixed(1)}%`;
        document.getElementById('conversion-change').textContent = `${(summary.avg_conversion_rate - 2.0).toFixed(1)}%`;
        document.getElementById('conversion-change').className = summary.avg_conversion_rate > 2.0 ? 'metric-change positive' : 'metric-change negative';
        
        // 关键指标
        document.getElementById('total-impressions').textContent = formatNumber(summary.total_impressions);
        document.getElementById('total-clicks').textContent = formatNumber(summary.total_clicks);
        document.getElementById('total-conversions').textContent = formatNumber(summary.total_conversions);
        document.getElementById('avg-cpc').textContent = `$${summary.avg_cpc.toFixed(2)}`;
        
        // 活动表现排行
        const activeCampaigns = campaigns.filter(c => c.status === 'active');
        activeCampaigns.sort((a, b) => {
            const roiA = (a.performance?.roi || 0);
            const roiB = (b.performance?.roi || 0);
            return roiB - roiA;
        });
        
        const topCampaigns = activeCampaigns.slice(0, 5);
        const topListEl = document.getElementById('top-campaigns-list');
        topListEl.innerHTML = topCampaigns.map((campaign, index) => {
            const perf = campaign.performance || {};
            return `
                <div class="top-campaign-item">
                    <div style="display: flex; align-items: center; flex: 1;">
                        <span class="campaign-rank">${index + 1}</span>
                        <div class="campaign-info-compact">
                            <h4>${campaign.name}</h4>
                            <p>${campaign.platform.toUpperCase()} | 预算: $${campaign.budget}</p>
                        </div>
                    </div>
                    <div class="campaign-metrics-compact">
                        <div class="metric-compact">
                            <div class="metric-compact-label">ROI</div>
                            <div class="metric-compact-value" style="color: var(--success-color);">${(perf.roi || 0).toFixed(1)}x</div>
                        </div>
                        <div class="metric-compact">
                            <div class="metric-compact-label">转化率</div>
                            <div class="metric-compact-value">${(perf.conversion_rate || 0).toFixed(1)}%</div>
                        </div>
                        <div class="metric-compact">
                            <div class="metric-compact-label">花费</div>
                            <div class="metric-compact-value">$${(perf.spend || 0).toFixed(0)}</div>
                        </div>
                    </div>
                </div>
            `;
        }).join('');
        
    } catch (error) {
        console.error('加载仪表盘失败:', error);
    }
}

// 加载实时监测数据
async function loadMonitorData() {
    try {
        const summary = await fetch(`${API_BASE}/campaigns/performance/summary`).then(r => r.json());
        const trends = await fetch(`${API_BASE}/campaigns/performance/trends`).then(r => r.json());
        const campaigns = await fetch(`${API_BASE}/campaigns/`).then(r => r.json());
        
        // 实时核心指标
        const liveMetrics = [
            { label: '总展示', value: formatNumber(summary.total_impressions), change: '+12.5%', positive: true, highlight: false },
            { label: '点击率', value: `${summary.avg_ctr}%`, change: '+0.3%', positive: true, highlight: true },
            { label: '转化率', value: `${summary.avg_conversion_rate}%`, change: '-0.2%', positive: false, highlight: false },
            { label: 'ROI', value: `${summary.overall_roi.toFixed(1)}x`, change: '+15%', positive: true, highlight: true },
            { label: '平均CPC', value: `$${summary.avg_cpc.toFixed(2)}`, change: '-8%', positive: true, highlight: false },
            { label: '总花费', value: `$${formatNumber(summary.total_spend)}`, change: '+5%', positive: false, highlight: false }
        ];
        
        const liveMetricsEl = document.getElementById('live-metrics');
        liveMetricsEl.innerHTML = liveMetrics.map(m => `
            <div class="live-metric-card ${m.highlight ? 'highlight' : ''}">
                <div class="live-metric-label">${m.label}</div>
                <div class="live-metric-value">${m.value}</div>
                <div class="live-metric-change ${m.positive ? 'positive' : 'negative'}">
                    ${m.positive ? '↑' : '↓'} ${m.change}
                </div>
            </div>
        `).join('');
        
        // 加载主趋势图表
        await loadMainTrendChart(trends, 'impressions');
        
        // 图表控制
        document.querySelectorAll('.chart-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.querySelectorAll('.chart-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                const metric = btn.dataset.metric;
                loadMainTrendChart(trends, metric);
            });
        });
        
        // 活动详细监测
        const activeCampaigns = campaigns.filter(c => c.status === 'active');
        const monitorListEl = document.getElementById('campaign-monitor-list');
        monitorListEl.innerHTML = activeCampaigns.map(campaign => {
            const perf = campaign.performance || {};
            return `
                <div class="campaign-monitor-item">
                    <div class="monitor-campaign-name">${campaign.name}</div>
                    <div class="monitor-metric">
                        <div class="monitor-metric-label">ROI</div>
                        <div class="monitor-metric-value" style="color: var(--success-color);">${(perf.roi || 0).toFixed(1)}x</div>
                    </div>
                    <div class="monitor-metric">
                        <div class="monitor-metric-label">CTR</div>
                        <div class="monitor-metric-value">${(perf.ctr || 0).toFixed(1)}%</div>
                    </div>
                    <div class="monitor-metric">
                        <div class="monitor-metric-label">花费</div>
                        <div class="monitor-metric-value">$${(perf.spend || 0).toFixed(0)}</div>
                    </div>
                </div>
            `;
        }).join('');
        
        // 智能执行建议
        const suggestions = [];
        
        if (summary.avg_ctr > 2.5) {
            suggestions.push({
                title: '增加预算扩大规模',
                desc: `点击率表现优秀(${summary.avg_ctr}%)，建议将表现好的活动预算增加30%以扩大规模效应`,
                priority: 'high'
            });
        }
        
        if (summary.avg_conversion_rate < 3.0) {
            suggestions.push({
                title: '优化转化路径',
                desc: `转化率(${summary.avg_conversion_rate}%)有提升空间，建议A/B测试新的广告创意和落地页`,
                priority: 'medium'
            });
        }
        
        if (summary.overall_roi > 3.5) {
            suggestions.push({
                title: '复制成功策略',
                desc: `ROI表现优秀(${summary.overall_roi.toFixed(1)}x)，建议将成功策略应用到其他活动`,
                priority: 'high'
            });
        }
        
        suggestions.push({
            title: '扩展优质受众',
            desc: '当前受众表现良好，可以测试相似受众群体扩大覆盖范围',
            priority: 'low'
        });
        
        document.getElementById('suggestions-count').textContent = `${suggestions.length} 条建议`;
        const suggestionsEl = document.getElementById('live-action-suggestions');
        suggestionsEl.innerHTML = suggestions.map(s => `
            <div class="live-suggestion-item">
                <div class="suggestion-header">
                    <span class="suggestion-title">${s.title}</span>
                    <span class="suggestion-priority ${s.priority}">${s.priority === 'high' ? '高优先级' : s.priority === 'medium' ? '中优先级' : '低优先级'}</span>
                </div>
                <div class="suggestion-desc">${s.desc}</div>
            </div>
        `).join('');
        
        // 实时更新
        if (window.monitorInterval) {
            clearInterval(window.monitorInterval);
        }
        window.monitorInterval = setInterval(() => {
            updateLiveMetrics();
        }, 5000);
        
    } catch (error) {
        console.error('加载监测数据失败:', error);
    }
}

// 加载主趋势图表
async function loadMainTrendChart(trends, metric = 'impressions') {
    const dailyData = trends.daily_data || [];
    if (dailyData.length === 0) return;
    
    const dates = dailyData.map(d => {
        const [year, month, day] = d.date.split('-');
        return `${parseInt(month)}/${parseInt(day)}`;
    });
    
    let data, label, color, maxValue;
    
    switch(metric) {
        case 'impressions':
            data = dailyData.map(d => d.impressions);
            label = '展示量';
            color = 'var(--primary-color)';
            maxValue = Math.max(...data) * 1.1;
            break;
        case 'clicks':
            data = dailyData.map(d => d.clicks);
            label = '点击量';
            color = 'var(--success-color)';
            maxValue = Math.max(...data) * 1.1;
            break;
        case 'spend':
            data = dailyData.map(d => d.spend);
            label = '花费';
            color = 'var(--warning-color)';
            maxValue = Math.max(...data) * 1.1;
            break;
        case 'roi':
            data = dailyData.map(d => d.roi);
            label = 'ROI';
            color = 'var(--success-color)';
            maxValue = Math.max(...data) * 1.1;
            break;
        default:
            return;
    }
    
    const chartEl = document.getElementById('main-trend-chart');
    if (!chartEl) return;
    
    const chartHeight = 280;
    const chartPadding = { top: 30, bottom: 10, left: 20, right: 20 };
    const chartAreaHeight = chartHeight - chartPadding.top - chartPadding.bottom;
    const chartAreaWidth = 1000; // 使用固定宽度，通过viewBox实现响应式
    
    // 确保maxValue不为0
    if (maxValue === 0 || !isFinite(maxValue)) {
        maxValue = 1;
    }
    
    // 计算SVG路径点 - 使用纯像素坐标
    const points = data.map((val, i) => {
        const x = chartPadding.left + (i / Math.max(data.length - 1, 1)) * (chartAreaWidth - chartPadding.left - chartPadding.right);
        const y = chartPadding.top + chartAreaHeight - ((val / maxValue) * chartAreaHeight);
        return { x: x, y: y };
    });
    
    // 创建polyline点字符串（纯像素坐标）
    const svgPoints = points.map(p => `${p.x},${p.y}`).join(' ');
    
    // 创建填充路径（用于渐变）
    const fillPath = 'M ' + points.map(p => `${p.x},${p.y}`).join(' L ') + 
                     ` L ${chartAreaWidth - chartPadding.right},${chartHeight - chartPadding.bottom}` +
                     ` L ${chartPadding.left},${chartHeight - chartPadding.bottom} Z`;
    
    // 使用实际颜色值而不是CSS变量
    const colorValue = color === 'var(--primary-color)' ? '#6366f1' :
                       color === 'var(--success-color)' ? '#10b981' :
                       color === 'var(--warning-color)' ? '#f59e0b' : color;
    
    chartEl.innerHTML = `
        <div style="position: relative; width: 100%; height: ${chartHeight}px; overflow: hidden;">
            <svg width="100%" height="${chartHeight}" viewBox="0 0 ${chartAreaWidth} ${chartHeight}" preserveAspectRatio="xMidYMid meet" style="display: block;">
                <defs>
                    <linearGradient id="chartGradient-${metric}" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" style="stop-color:${colorValue};stop-opacity:0.3" />
                        <stop offset="100%" style="stop-color:${colorValue};stop-opacity:0" />
                    </linearGradient>
                </defs>
                <!-- 填充区域 -->
                <path 
                    d="${fillPath}"
                    fill="url(#chartGradient-${metric})"
                />
                <!-- 折线 -->
                <polyline 
                    points="${svgPoints}"
                    fill="none"
                    stroke="${colorValue}"
                    stroke-width="3"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                />
                <!-- 数据点 -->
                ${points.map((p, i) => {
                    return `<circle cx="${p.x}" cy="${p.y}" r="5" fill="${colorValue}" stroke="white" stroke-width="2" />`;
                }).join('')}
                <!-- 标题 -->
                <text x="${chartAreaWidth / 2}" y="20" text-anchor="middle" font-size="14" font-weight="600" fill="#1e293b">${label}趋势</text>
            </svg>
        </div>
        <div style="display: flex; justify-content: space-between; margin-top: 12px; padding: 0 2%; font-size: 11px; color: #64748b; gap: 4px; flex-wrap: nowrap; overflow-x: auto;">
            ${dates.map(d => `<span style="flex-shrink: 0; white-space: nowrap;">${d}</span>`).join('')}
        </div>
    `;
}

// 更新实时指标
function updateLiveMetrics() {
    const cards = document.querySelectorAll('.live-metric-card');
    cards.forEach(card => {
        card.style.animation = 'none';
        setTimeout(() => {
            card.style.animation = 'pulse-border 3s ease-in-out infinite';
        }, 10);
    });
}

// 加载复盘数据 - 建设性建议
async function loadReviewData() {
    try {
        const campaigns = await fetch(`${API_BASE}/campaigns/`).then(r => r.json());
        const summary = await fetch(`${API_BASE}/campaigns/performance/summary`).then(r => r.json());
        const period = document.getElementById('review-period')?.value || '7';
        
        // 核心洞察
        let bestCampaign = null;
        let bestROI = 0;
        let needsOptimization = 0;
        
        campaigns.forEach(c => {
            if (c.performance && c.status === 'active') {
                const roi = c.performance.roi || 0;
                if (roi > bestROI) {
                    bestROI = roi;
                    bestCampaign = c;
                }
                if (roi < 2.0) {
                    needsOptimization++;
                }
            }
        });
        
        const insights = [
            { title: '最佳表现活动', value: bestCampaign ? bestCampaign.name : '暂无', type: 'success' },
            { title: '总投入', value: `$${formatNumber(summary.total_spend)}`, type: 'info' },
            { title: '平均ROI', value: `${summary.overall_roi.toFixed(1)}x`, type: 'success' },
            { title: '需要优化', value: `${needsOptimization}个活动`, type: needsOptimization > 0 ? 'warning' : 'success' }
        ];
        
        const insightsEl = document.getElementById('insights-grid');
        insightsEl.innerHTML = insights.map(i => `
            <div class="insight-card ${i.type}">
                <div class="insight-title">${i.title}</div>
                <div class="insight-value">${i.value}</div>
                <div class="insight-desc">基于${period}天数据</div>
            </div>
        `).join('');
        
        // 关键发现
        const findings = [];
        
        const platformStats = {};
        campaigns.forEach(c => {
            if (c.performance && c.status === 'active') {
                const platform = c.platform;
                if (!platformStats[platform]) {
                    platformStats[platform] = { count: 0, totalROI: 0 };
                }
                platformStats[platform].count++;
                platformStats[platform].totalROI += c.performance.roi || 0;
            }
        });
        
        let bestPlatform = null;
        let bestPlatformROI = 0;
        for (const [platform, stats] of Object.entries(platformStats)) {
            const avgROI = stats.totalROI / stats.count;
            if (avgROI > bestPlatformROI) {
                bestPlatformROI = avgROI;
                bestPlatform = platform.toUpperCase();
            }
        }
        
        if (bestPlatform) {
            findings.push(`${bestPlatform}平台表现最佳，平均ROI达到${bestPlatformROI.toFixed(1)}x，建议加大投放`);
        }
        
        if (summary.avg_ctr > 2.5) {
            findings.push(`整体点击率(${summary.avg_ctr}%)表现优秀，说明广告创意吸引人，可以增加预算扩大规模`);
        }
        
        if (bestCampaign && bestCampaign.performance) {
            const perf = bestCampaign.performance;
            findings.push(`${bestCampaign.name}表现突出，ROI达到${(perf.roi || 0).toFixed(1)}x，转化率${(perf.conversion_rate || 0)}%`);
        }
        
        if (summary.overall_roi > 3.5) {
            findings.push(`整体ROI(${summary.overall_roi.toFixed(1)}x)表现优秀，建议将成功策略复制到新活动`);
        } else {
            findings.push(`整体ROI有提升空间，建议优化低效活动，重新分配预算到表现好的活动`);
        }
        
        const findingsEl = document.getElementById('key-findings');
        findingsEl.innerHTML = findings.map(f => `
            <div class="finding-item">
                <div class="finding-text">💡 ${f}</div>
            </div>
        `).join('');
        
        // 可执行优化建议
        const optimizations = [];
        
        if (bestCampaign && bestCampaign.performance && (bestCampaign.performance.roi || 0) > 3.0) {
            optimizations.push({
                title: '扩大成功活动预算',
                impact: '预计ROI提升20%',
                desc: `将${bestCampaign.name}的预算增加30-50%，以扩大规模效应`,
                steps: [
                    '进入活动管理页面',
                    `找到"${bestCampaign.name}"`,
                    '点击编辑，将预算从$' + bestCampaign.budget + '增加到$' + (bestCampaign.budget * 1.4).toFixed(0),
                    '保存并观察3-5天效果'
                ]
            });
        }
        
        if (bestPlatform) {
            optimizations.push({
                title: '复制成功策略到其他平台',
                impact: '预计覆盖提升50%',
                desc: `将${bestPlatform}平台的成功策略应用到其他平台进行测试`,
                steps: [
                    '分析' + bestPlatform + '平台的成功要素',
                    '创建新活动，选择其他平台',
                    '应用相同的受众定位和创意策略',
                    '设置测试预算，观察效果'
                ]
            });
        }
        
        if (needsOptimization > 0) {
            optimizations.push({
                title: '优化低效活动',
                impact: '预计节省预算30%',
                desc: `有${needsOptimization}个活动ROI低于2x，建议暂停或优化`,
                steps: [
                    '查看活动列表，筛选ROI < 2x的活动',
                    '分析低效原因（受众、创意、出价）',
                    '尝试优化或暂停低效活动',
                    '将预算重新分配到表现好的活动'
                ]
            });
        }
        
        optimizations.push({
            title: '测试新受众群体',
            impact: '预计发现新增长点',
            desc: '基于成功受众特征，测试相似受众群体',
            steps: [
                '分析成功活动的受众特征',
                '创建相似受众测试活动',
                '设置较小测试预算（$100-200）',
                '观察3-7天，评估效果后决定是否扩大'
            ]
        });
        
        const optimizationsEl = document.getElementById('optimization-actions');
        optimizationsEl.innerHTML = optimizations.map((opt, idx) => `
            <div class="optimization-item">
                <div class="optimization-header">
                    <span class="optimization-title">${idx + 1}. ${opt.title}</span>
                    <span class="optimization-impact">${opt.impact}</span>
                </div>
                <div class="optimization-desc">${opt.desc}</div>
                <div class="optimization-steps">
                    ${opt.steps.map((step, stepIdx) => `
                        <div class="optimization-step">
                            <span class="step-number-small">${stepIdx + 1}</span>
                            <span>${step}</span>
                        </div>
                    `).join('')}
                </div>
            </div>
        `).join('');
        
        // 快速迭代计划
        const iterationSteps = [
            { number: 1, title: '立即执行高优先级优化', desc: '执行ROI > 3.5x活动的预算扩大，预计3天内完成', timeline: '今天' },
            { number: 2, title: '复制成功策略', desc: '将最佳平台策略应用到其他平台，创建2-3个测试活动', timeline: '本周' },
            { number: 3, title: '优化低效活动', desc: '暂停或优化ROI < 2x的活动，重新分配预算', timeline: '本周' },
            { number: 4, title: '测试新受众', desc: '基于成功受众创建相似受众测试，预算$100-200', timeline: '下周' }
        ];
        
        const iterationEl = document.getElementById('iteration-steps');
        iterationEl.innerHTML = iterationSteps.map(s => `
            <div class="iteration-step">
                <div class="iteration-step-number">${s.number}</div>
                <div class="iteration-step-content">
                    <h5>${s.title}</h5>
                    <p>${s.desc}</p>
                    <div class="iteration-timeline">⏰ ${s.timeline}</div>
                </div>
            </div>
        `).join('');
        
    } catch (error) {
        console.error('加载复盘数据失败:', error);
    }
}

// 加载广告活动列表
async function loadCampaigns(statusFilter = 'all') {
    try {
        const campaigns = await fetch(`${API_BASE}/campaigns/`).then(r => r.json());
        let filteredCampaigns = campaigns;
        
        if (statusFilter !== 'all') {
            filteredCampaigns = campaigns.filter(c => c.status === statusFilter);
        }
        
        const listEl = document.getElementById('campaigns-list');
        
        if (filteredCampaigns.length === 0) {
            listEl.innerHTML = '<p style="text-align: center; color: #999; padding: 40px;">暂无广告活动，点击上方按钮创建</p>';
            return;
        }
        
        listEl.innerHTML = filteredCampaigns.map(campaign => {
            const perf = campaign.performance || {};
            return `
                <div class="campaign-card">
                    <div class="campaign-info">
                        <h3>${campaign.name} <span class="badge badge-${campaign.status}">${getStatusText(campaign.status)}</span></h3>
                        <p>平台: ${campaign.platform.toUpperCase()} | 预算: $${campaign.budget} | 创建时间: ${new Date(campaign.created_at).toLocaleString()}</p>
                        ${campaign.status === 'active' && perf.roi ? `
                            <p style="margin-top: 8px;">
                                <span style="color: var(--success-color); font-weight: 600;">ROI: ${perf.roi.toFixed(1)}x</span> | 
                                <span>转化率: ${perf.conversion_rate.toFixed(1)}%</span> | 
                                <span>花费: $${perf.spend.toFixed(0)}</span>
                            </p>
                        ` : ''}
                    </div>
                    <div class="campaign-actions">
                        ${campaign.status === 'draft' ? `<button class="btn btn-primary" onclick="activateCampaign('${campaign.id}')">激活</button>` : ''}
                        ${campaign.status === 'active' ? `<button class="btn btn-secondary" onclick="pauseCampaign('${campaign.id}')">暂停</button>` : ''}
                        <button class="btn btn-secondary" onclick="deleteCampaign('${campaign.id}')">删除</button>
                    </div>
                </div>
            `;
        }).join('');
        
        // 设置筛选器
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                loadCampaigns(btn.dataset.status);
            });
        });
    } catch (error) {
        console.error('加载活动列表失败:', error);
    }
}

// 显示创建活动模态框
function showCreateCampaignModal() {
    document.getElementById('create-campaign-modal').style.display = 'block';
}

// 关闭模态框
function closeModal() {
    document.getElementById('create-campaign-modal').style.display = 'none';
    document.getElementById('create-campaign-form').reset();
}

// 设置创建活动表单
function setupCreateCampaignForm() {
    const form = document.getElementById('create-campaign-form');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const campaignData = {
            name: document.getElementById('campaign-name').value,
            platform: document.getElementById('campaign-platform').value,
            budget: parseFloat(document.getElementById('campaign-budget').value),
            target_audience: parseJSONSafely(document.getElementById('campaign-audience').value),
            ad_creative: {}
        };
        
        try {
            const response = await fetch(`${API_BASE}/campaigns/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(campaignData)
            });
            
            if (response.ok) {
                closeModal();
                loadCampaigns();
                loadDashboard();
                alert('广告活动创建成功！');
            } else {
                alert('创建失败，请重试');
            }
        } catch (error) {
            console.error('创建活动失败:', error);
            alert('创建失败: ' + error.message);
        }
    });
}

// 激活活动
async function activateCampaign(id) {
    try {
        await fetch(`${API_BASE}/campaigns/${id}/activate`, { method: 'POST' });
        loadCampaigns();
        loadDashboard();
    } catch (error) {
        console.error('激活失败:', error);
    }
}

// 暂停活动
async function pauseCampaign(id) {
    try {
        await fetch(`${API_BASE}/campaigns/${id}/pause`, { method: 'POST' });
        loadCampaigns();
        loadDashboard();
    } catch (error) {
        console.error('暂停失败:', error);
    }
}

// 删除活动
async function deleteCampaign(id) {
    if (!confirm('确定要删除这个广告活动吗？')) return;
    
    try {
        await fetch(`${API_BASE}/campaigns/${id}`, { method: 'DELETE' });
        loadCampaigns();
        loadDashboard();
    } catch (error) {
        console.error('删除失败:', error);
    }
}

// AI模式切换
let currentAIMode = 'chat';
function switchAIMode(mode) {
    currentAIMode = mode;
    
    // 如果不在AI助手标签页，先切换到AI助手
    const aiTab = document.querySelector('[data-tab="ai-assistant"]');
    if (!aiTab.classList.contains('active')) {
        aiTab.click();
    }
    
    // 更新模式按钮状态
    document.querySelectorAll('.ai-mode-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-mode="${mode}"]`)?.classList.add('active');
    
    // 显示对应的内容
    document.querySelectorAll('.ai-mode-content').forEach(content => {
        content.style.display = 'none';
    });
    
    if (mode === 'chat') {
        document.getElementById('ai-chat-mode').style.display = 'block';
    } else if (mode === 'create') {
        document.getElementById('ai-create-mode').style.display = 'block';
    } else if (mode === 'analyze') {
        document.getElementById('ai-analyze-mode').style.display = 'block';
    }
}

// 发送AI消息
async function sendAIMessage() {
    const input = document.getElementById('ai-chat-input');
    const message = input.value.trim();
    if (!message) return;
    
    const messagesEl = document.getElementById('ai-chat-messages');
    
    // 添加用户消息
    addMessage(messagesEl, message, 'user');
    input.value = '';
    
    // 显示加载状态
    const loadingId = addMessage(messagesEl, '正在思考...', 'ai', true);
    
    try {
        const response = await fetch(`${API_BASE}/ai/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: message,
                context: {}
            })
        });
        
        const data = await response.json();
        
        // 移除加载消息，添加AI回复
        removeMessage(loadingId);
        addMessage(messagesEl, data.answer || data.response || data.message || '抱歉，我暂时无法回答这个问题。', 'ai');
        
        // 自动滚动到底部
        messagesEl.scrollTop = messagesEl.scrollHeight;
    } catch (error) {
        removeMessage(loadingId);
        addMessage(messagesEl, '抱歉，发生了错误，请稍后重试。', 'ai');
        console.error('AI对话失败:', error);
    }
}

// 快速问题
function sendQuickQuestion(question) {
    document.getElementById('ai-chat-input').value = question;
    sendAIMessage();
}

// 发送创建请求
async function sendCreateRequest() {
    const input = document.getElementById('ai-create-input');
    const message = input.value.trim();
    if (!message) return;
    
    const messagesEl = document.getElementById('ai-create-messages');
    addMessage(messagesEl, message, 'user');
    input.value = '';
    
    const loadingId = addMessage(messagesEl, '正在分析你的需求，生成广告策略...', 'ai', true);
    
    try {
        const response = await fetch(`${API_BASE}/ai/suggest-campaign`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: message,
                context: {}
            })
        });
        
        const data = await response.json();
        removeMessage(loadingId);
        
        let responseText = data.suggestion || data.message || '已收到你的需求，正在生成广告策略...';
        if (data.campaign) {
            responseText += `\n\n建议创建以下活动：\n- 名称：${data.campaign.name || '待定'}\n- 平台：${data.campaign.platform || '待定'}\n- 预算：$${data.campaign.budget || '待定'}`;
        }
        
        addMessage(messagesEl, responseText, 'ai');
        messagesEl.scrollTop = messagesEl.scrollHeight;
    } catch (error) {
        removeMessage(loadingId);
        addMessage(messagesEl, '抱歉，创建建议生成失败，请稍后重试。', 'ai');
        console.error('创建建议失败:', error);
    }
}

// 发送分析请求
async function sendAnalyzeRequest() {
    const input = document.getElementById('ai-analyze-input');
    const message = input.value.trim();
    if (!message) return;
    
    const messagesEl = document.getElementById('ai-analyze-messages');
    addMessage(messagesEl, message, 'user');
    input.value = '';
    
    const loadingId = addMessage(messagesEl, '正在分析数据...', 'ai', true);
    
    try {
        // 先获取当前数据
        const campaigns = await fetch(`${API_BASE}/campaigns/`).then(r => r.json());
        const summary = await fetch(`${API_BASE}/campaigns/performance/summary`).then(r => r.json());
        
        const response = await fetch(`${API_BASE}/ai/analyze-performance`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                query: message,
                context: {
                    campaigns: campaigns,
                    summary: summary
                }
            })
        });
        
        const data = await response.json();
        removeMessage(loadingId);
        
        const analysisText = data.analysis || data.message || generateQuickAnalysis(summary, campaigns);
        addMessage(messagesEl, analysisText, 'ai');
        messagesEl.scrollTop = messagesEl.scrollHeight;
    } catch (error) {
        removeMessage(loadingId);
        addMessage(messagesEl, generateQuickAnalysis(await fetch(`${API_BASE}/campaigns/performance/summary`).then(r => r.json()), await fetch(`${API_BASE}/campaigns/`).then(r => r.json())), 'ai');
        console.error('分析失败:', error);
    }
}

// 生成快速分析
function generateQuickAnalysis(summary, campaigns) {
    let analysis = `📊 数据分析结果：\n\n`;
    analysis += `总体表现：\n`;
    analysis += `- 总ROI: ${summary.overall_roi.toFixed(1)}x\n`;
    analysis += `- 平均转化率: ${summary.avg_conversion_rate.toFixed(1)}%\n`;
    analysis += `- 平均CTR: ${summary.avg_ctr.toFixed(2)}%\n`;
    analysis += `- 总花费: $${summary.total_spend.toFixed(0)}\n\n`;
    
    const activeCampaigns = campaigns.filter(c => c.status === 'active');
    if (activeCampaigns.length > 0) {
        analysis += `活跃活动数: ${activeCampaigns.length}\n`;
        const bestCampaign = activeCampaigns.reduce((best, c) => {
            const roi = c.performance?.roi || 0;
            return (roi > (best.performance?.roi || 0)) ? c : best;
        }, activeCampaigns[0]);
        if (bestCampaign.performance) {
            analysis += `最佳表现活动: ${bestCampaign.name} (ROI: ${bestCampaign.performance.roi.toFixed(1)}x)\n`;
        }
    }
    
    return analysis;
}

// 添加消息到聊天
function addMessage(container, text, type, isLoading = false) {
    const messageId = 'msg-' + Date.now() + '-' + Math.random();
    const messageEl = document.createElement('div');
    messageEl.id = messageId;
    messageEl.className = `ai-message ai-message-${type}`;
    
    const avatar = type === 'user' ? '👤' : '🤖';
    messageEl.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">
            <div class="message-text">${text.replace(/\n/g, '<br>')}</div>
        </div>
    `;
    
    container.appendChild(messageEl);
    container.scrollTop = container.scrollHeight;
    
    return messageId;
}

// 移除消息
function removeMessage(messageId) {
    const messageEl = document.getElementById(messageId);
    if (messageEl) {
        messageEl.remove();
    }
}

// 处理聊天输入框回车
function handleChatKeyPress(event) {
    if (event.key === 'Enter') {
        sendAIMessage();
    }
}

// 工具函数
function getStatusText(status) {
    const statusMap = {
        'draft': '草稿',
        'active': '活跃',
        'paused': '已暂停',
        'completed': '已完成'
    };
    return statusMap[status] || status;
}

function parseJSONSafely(str) {
    if (!str || !str.trim()) return {};
    try {
        return JSON.parse(str);
    } catch (e) {
        return {};
    }
}

function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

// 点击模态框外部关闭
window.onclick = function(event) {
    const modal = document.getElementById('create-campaign-modal');
    if (event.target === modal) {
        closeModal();
    }
}
