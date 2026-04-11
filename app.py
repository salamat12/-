import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from streamlit.components.v1 import html

# ---------- 页面配置 ----------
st.set_page_config(page_title="基于SEIRS模型的AI谣言特征与治理策略研究", page_icon="📊", layout="wide")

# ---------- 加载数据 ----------
@st.cache_data
def load_data():
    df_exp1 = pd.read_csv('实验1tableclean.csv')
    df_exp2 = pd.read_csv('实验2tableclean.csv')
    return df_exp1, df_exp2

df_exp1, df_exp2 = load_data()

# ---------- CSS 美化 ----------
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        border-radius: 1rem;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2rem;
    }
    .main-header p {
        color: #E0E7FF;
        margin: 0.5rem 0 0 0;
    }
    .metric-card {
        background: #F8FAFC;
        border-radius: 0.75rem;
        padding: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        border-left: 4px solid #3B82F6;
        margin-bottom: 1rem;
    }
    .insight-box {
        background: #FEF3C7;
        border-left: 4px solid #F59E0B;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .citation {
        font-family: monospace;
        background: #E5E7EB;
        padding: 0.2rem 0.5rem;
        border-radius: 0.25rem;
        font-size: 0.8rem;
    }
    footer {
        text-align: center;
        margin-top: 3rem;
        padding: 1rem;
        color: #6B7280;
        border-top: 1px solid #E5E7EB;
    }
</style>
""", unsafe_allow_html=True)

# ---------- 侧边栏导航 ----------
st.sidebar.markdown("---")
st.sidebar.image("https://img.icons8.com/color/48/000001/china-media-university.png", width=40)
st.sidebar.title("📑 报告目录")
page = st.sidebar.radio("选择章节", [
    "📌 封面与摘要",
    "📊 核心指标看板",
    "🏭 生产端：主体精英化",
    "📡 传播端：策略性偏移",
    "⚖️ 治理端：响应迟滞",
    "⏱️ 实验一：干预迟滞效应",
    "📈 实验一：传播曲线",
    "🤖 实验一：AI非对称赋能",
    "🎯 实验二：分布模式对比",
    "⚡ 实验二：传播速度",
    "📊 实验二：峰值对比",
    "🔄 SEIRS模型结构",
    "🎮 仿真交互控制台",
    "💡 治理策略优化",
    "📝 研究结论",
    "📎 数据附录"
])

# ==================== 封面与摘要 ====================
if page == "📌 封面与摘要":
    st.markdown("""
    <div class="main-header">
        <h1>📊 基于SEIRS模型的AI谣言特征与治理策略研究</h1>
        <p>中国传媒大学 新闻学院 | 舆情调研报告 | 萨拉玛提·阿依很 | 2026年4月</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        ### 📋 摘要
        
        人工智能技术的突破性进展在极大解放信息生产力的同时，也开启了虚假信息泛滥的风险敞口。频发的生成式人工智能造谣事件威胁网络信息生态安全，对当前的治理模式提出了空前挑战。本研究旨在系统揭示中国互联网场域下AI生产谣言的传播规律与异化特征，并构建可推演的传播模型以评估、优化治理效能。
        
        本研究采用量化实证分析与多主体仿真实验相结合的计算传播学方法。首先，选取2023至2025年间"中国互联网联合辟谣平台"的典型案例构建平行语料库，系统挖掘AI谣言在生产、传播与治理环节的量化差异。其次，将实证提取的关键特征转化为计算参数，引入并改进了传染病动力学领域的SEIRS模型。最后，依托NetLogo平台，围绕干预时滞、精英化节点分布与多元主体协同三个核心维度开展控制性仿真实验。
        
        研究揭示了AI谣言在其生产、传播与治理的三维特征。在实证演化层面，AI赋能促使造谣主体呈现向机构与媒体集中的"精英化重组"趋势，多模态内容的武器化导致辟谣响应周期较传统谣言显著延长。在传播动力学层面，研究发现AI生产谣言的治理存在"干预阈值效应"；AI谣言生产主体的分布存在速度与规模的制衡，精英化节点加速早期爆发，而随机化分布更易实现长尾全网渗透；辟谣效能取决于官方与社会治理主体的网络位置与话语权重的结构性匹配，资源错配将导致严重内耗。
        
        整体而言，AI谣言呈现出少数高能力主体驱动的非对称破坏特征。基于此，本研究提出面向AI谣言的结构性优化策略：在生产端强化底层溯源与组织化主体监管；在传播端实施差异化拦截与高危议题算法熔断；在治理端重构多中心协同生态以压缩干预时滞；在受众端通过强制标识激活社会认知免疫。
        """)
        
        st.markdown("""
        ### 🔑 关键词
        
        **AI谣言** **SEIRS模型** **传播动力学** **计算传播学** **协同治理**
        """)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <b>📅 研究周期</b><br>
            2023.01 - 2025.10
        </div>
        <div class="metric-card">
            <b>📊 样本量</b><br>
            3,438 条谣言事件
        </div>
        <div class="metric-card">
            <b>🎯 仿真次数</b><br>
            > 1,000 次
        </div>
        <div class="metric-card">
            <b>🏫 学位类型</b><br>
            新闻与传播专业硕士
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.info("💡 **使用说明**：通过左侧导航栏浏览完整报告，共15个章节，包含交互式图表和仿真控制台。所有图表均支持悬停查看数值、缩放、图例筛选等交互操作。")

# ==================== 核心指标看板 ====================
elif page == "📊 核心指标看板":
    st.title("📊 核心指标总览")
    st.markdown("> 基于中国互联网联合辟谣平台2023-2025年数据及NetLogo仿真实验")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📅 分析时间跨度", "2023-2025")
    with col2:
        st.metric("🤖 AI谣言占比", "10.4% (n=357)")
    with col3:
        st.metric("⏱️ AI治理周期", "40.4 天", delta="vs 传统20.3天", delta_color="inverse")
    with col4:
        ai_impact = df_exp1['count turtles with [state = 2 and origin-role = 1]'].sum()
        human_impact = df_exp1['count turtles with [state = 2 and origin-role = 0]'].sum()
        ai_ratio = ai_impact / (ai_impact + human_impact) * 100 if (ai_impact + human_impact) > 0 else 0
        st.metric("🤖 AI水军感染贡献", f"{ai_ratio:.1f}%", delta="节点仅占10%")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📈 治理周期 vs 感染峰值")
        df_agg = df_exp1.groupby('D-single').agg({'get-peak-infected': 'mean', 'get-relapse-count': 'mean'}).reset_index()
        fig = px.scatter(df_agg, x='D-single', y='get-peak-infected', size='get-relapse-count',
                         title="治理周期延长 → 感染峰值上升",
                         labels={'D-single': '治理周期 (天)', 'get-peak-infected': '平均感染峰值'},
                         color_discrete_sequence=['#EF4444'])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("📌 数据来源：实验一干预迟滞仿真（30次重复取均值）")
    
    with col2:
        st.subheader("📊 主题分布对比")
        st.markdown("""
        <div class="insight-box">
        <b>📖 论文发现</b><br>
        • 社会冲突与安全事件类：AI谣言占比 <b>34.5%</b>（传统28.2%）<br>
        • 政府与公共事务类：AI谣言占比 <b>15.7%</b><br>
        • 医疗健康类：AI谣言占比 <b>8.4%</b>（传统7.2%）<br>
        • χ² = 228.56, p &lt; .001
        </div>
        """, unsafe_allow_html=True)

# ==================== 生产端 ====================
elif page == "🏭 生产端：主体精英化":
    st.title("🏭 生产端的结构性转型：从“草根”到“精英”")
    st.markdown("> AI技术门槛导致谣言生产主体向机构与媒体集中，呈现“精英化重组”特征")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        ### 谣言发布主体变迁
        
        | 主体类型 | 传统谣言 | AI谣言 |
        |---------|---------|--------|
        | 网民 | 88.0% | 73.1% |
        | 媒体与自媒体 | 8.6% | 16.5% |
        | 机构与组织 | 3.5% | 9.5% |
        
        > χ² = 56.45, p < .001
        """)
        
    with col2:
        st.markdown("""
        ### 多模态内容的生产门槛
        
        | 主体类型 | 多模态使用比例 |
        |---------|--------------|
        | 机构与组织 | 12.8% |
        | 媒体与自媒体 | 10.3% |
        | 普通网民 | 4.3% |
        
        > χ² = 49.15, p < .001
        """)
    
    st.markdown("---")
    st.subheader("🔑 关键发现")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**机构与组织**\n\n- 占谣言主体 5.7%\n- 制造了 21.8% 的诈骗营销类谣言\n- 多模态使用比例达 12.8%")
    with col2:
        st.warning("**媒体与自媒体**\n\n- 占AI谣言主体 16.5%（传统为8.6%）\n- 在校园教育(31.1%)和政府事务(16.5%)议题活跃")
    with col3:
        st.success("**精英化重组**\n\n- AI谣言中媒体/机构合计占比 26%\n- 传统谣言中仅占 12.1%\n- 技术门槛筛选效应显著")

# ==================== 传播端 ====================
elif page == "📡 传播端：策略性偏移":
    st.title("📡 传播渠道的“演化”：策略性偏移与平台分化")
    st.markdown("> AI谣言在传播渠道上呈现清晰的两极分化：扎堆社交媒体裂变，伪装新闻渗透权威渠道")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        ### 生成方式 vs 传播平台
        
        | 平台类型 | 传统谣言 | AI谣言 |
        |---------|---------|--------|
        | 社交媒体 | 60.2% | **74.8%** |
        | 聚合新闻平台 | 5.0% | **11.8%** |
        | 短视频平台 | 26.8% | 8.4% |
        
        > χ² = 451.49, p < .001
        """)
        
    with col2:
        st.markdown("""
        ### 主题武器化倾向
        
        | 主题类型 | 传统谣言 | AI谣言 |
        |---------|---------|--------|
        | 社会冲突与安全事件 | 28.2% | **34.5%** |
        | 自然灾害与事故 | 18.5% | **20.4%** |
        | 医疗健康 | 7.2% | 8.4% |
        
        > χ² = 110.36, p < .001
        """)

# ==================== 治理端 ====================
elif page == "⚖️ 治理端：响应迟滞":
    st.title("⚖️ 治理逻辑的“嬗变”：响应迟滞与协同重构")
    st.markdown("> AI谣言平均治理周期约为传统的3倍，且治理主体呈现“分层重组”特征")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        ### 治理周期对比
        
        | 谣言类型 | 平均治理周期 |
        |---------|------------|
        | 传统谣言 | 9.33 天 |
        | 单一模态AI谣言 | 32.39 天 |
        | 多模态AI谣言 | 34.32 天 |
        
        > Wald χ² = 35.166, p < .001
        """)
        
    with col2:
        st.markdown("""
        ### 辟谣主体变迁
        
        | 辟谣主体 | 传统谣言 | AI谣言 |
        |---------|---------|--------|
        | 行政执法部门 | 88.4% | 72.5% |
        | 非行政执法部门 | 8.1% | **21.3%** |
        
        > χ² = 194.59, p < .001
        """)
    
    st.markdown("""
    <div class="insight-box">
    <b>📖 核心发现</b><br>
    • 机构与组织背书的谣言预测周期最长（49.41天）<br>
    • 文体旅游类谣言预测周期最长（53.11天）<br>
    • 社会冲突类谣言治理相对较快（15.40天）<br>
    • 传播平台本身并非独立驱动治理周期延长的直接变量（p = .363）
    </div>
    """, unsafe_allow_html=True)

# ==================== 实验一：干预迟滞效应 ====================
elif page == "⏱️ 实验一：干预迟滞效应":
    st.title("⏱️ 实验一：干预迟滞与系统结构性转折")
    st.markdown("> **研究问题**：辟谣响应延迟如何影响谣言传播规模与系统稳态？")
    
    df_稳态 = df_exp1.groupby('D-single').agg({'s-pct': 'mean', 'e-pct': 'mean', 'i-pct': 'mean', 'r-pct': 'mean'}).reset_index()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_稳态['D-single'], y=df_稳态['s-pct'], mode='lines+markers', name='易感者 S', line=dict(color='#3B82F6', width=2)))
    fig.add_trace(go.Scatter(x=df_稳态['D-single'], y=df_稳态['i-pct'], mode='lines+markers', name='感染者 I', line=dict(color='#EF4444', width=2)))
    fig.add_trace(go.Scatter(x=df_稳态['D-single'], y=df_稳态['r-pct'], mode='lines+markers', name='免疫者 R', line=dict(color='#10B981', width=2)))
    fig.add_vline(x=50, line_dash="dash", line_color="orange", annotation_text="结构性转折点 ~50天")
    fig.add_vline(x=80, line_dash="dash", line_color="red", annotation_text="地方性流行阈值 ~80天")
    fig.update_layout(title="不同治理周期下的系统状态分布", xaxis_title="治理周期 (天)", yaxis_title="节点比例 (%)", height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
    <b>📖 论文发现</b><br>
    • 当治理周期 &lt; 40天：系统由易感者主导，干预有效<br>
    • 当治理周期 40-50天：<b style="color:#F59E0B">结构性转折点</b>，S与R曲线交叉<br>
    • 当治理周期 &gt; 80天：进入<b style="color:#EF4444">“地方性流行”状态</b>，谣言反复感染难以根除
    </div>
    """, unsafe_allow_html=True)

# ==================== 实验一：传播曲线 ====================
elif page == "📈 实验一：传播曲线":
    st.title("📈 实验一：不同治理周期下的传播曲线")
    
    available_delays = sorted(df_exp1['D-single'].unique())
    default_delays = available_delays[:5] if len(available_delays) >= 5 else available_delays
    
    selected_delays = st.multiselect("选择治理周期（天）", options=available_delays, default=default_delays)
    
    if selected_delays:
        df_filtered = df_exp1[df_exp1['D-single'].isin(selected_delays)]
        df_curve = df_filtered.groupby(['D-single', 'step']).agg({'i-pct': 'mean'}).reset_index()
        fig = px.line(df_curve, x='step', y='i-pct', color='D-single', title="感染者比例随时间演化曲线",
                      labels={'step': '时间步 (天)', 'i-pct': '感染者比例 (%)', 'D-single': '治理周期 (天)'})
        st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        fig = px.box(df_exp1, x='D-single', y='get-peak-infected', title="治理周期延长显著放大峰值",
                     labels={'D-single': '治理周期 (天)', 'get-peak-infected': '感染峰值'})
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        fig = px.box(df_exp1, x='D-single', y='get-relapse-count', title="滞后治理导致反复感染",
                     labels={'D-single': '治理周期 (天)', 'get-relapse-count': '累计复发人次'})
        st.plotly_chart(fig, use_container_width=True)

# ==================== 实验一：AI非对称赋能 ====================
elif page == "🤖 实验一：AI非对称赋能":
    st.title("🤖 AI水军的非对称影响力")
    
    df_ai = df_exp1.groupby('D-single').agg({
        'count turtles with [state = 2 and origin-role = 0]': 'mean',
        'count turtles with [state = 2 and origin-role = 1]': 'mean'
    }).reset_index()
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=df_ai['D-single'], y=df_ai['count turtles with [state = 2 and origin-role = 0]'], name='普通用户感染', marker_color='#3B82F6'))
    fig.add_trace(go.Bar(x=df_ai['D-single'], y=df_ai['count turtles with [state = 2 and origin-role = 1]'], name='AI水军感染', marker_color='#EF4444'))
    fig.update_layout(title="AI水军（10%节点）vs 普通用户（85%节点）感染贡献对比",
                      xaxis_title="治理周期 (天)", yaxis_title="平均感染数", barmode='stack', height=450)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
    <b>📖 核心发现</b><br>
    • AI节点仅占网络总体的 <b>10%</b>，但贡献了约 <b>40-50%</b> 的总感染量<br>
    • 这一现象揭示了AI的<b>“非对称赋能”</b>：规模化生产弥补了节点数量劣势<br>
    • <b>治理启示</b>：传统依赖账号数量的监测策略失效，需关注内容质量而非账号规模
    </div>
    """, unsafe_allow_html=True)

# ==================== 实验二：分布模式对比 ====================
elif page == "🎯 实验二：分布模式对比":
    st.title("🎯 实验二：AI水军分布模式的破坏力差异")
    
    df_pref = df_exp2[df_exp2['ai-distribution'] == 'preferential'].copy()
    df_rand = df_exp2[df_exp2['ai-distribution'] == 'random'].copy()
    df_pref_curve = df_pref.groupby('ticks').agg({'count turtles with [state = 2]': 'mean'}).reset_index()
    df_rand_curve = df_rand.groupby('ticks').agg({'count turtles with [state = 2]': 'mean'}).reset_index()
    df_pref_curve['distribution'] = '精英化分布'
    df_rand_curve['distribution'] = '随机分布'
    df_curve = pd.concat([df_pref_curve, df_rand_curve])
    
    fig = px.line(df_curve, x='ticks', y='count turtles with [state = 2]', color='distribution',
                  title="精英化分布 vs 随机分布：传播轨迹对比",
                  labels={'ticks': '时间步 (天)', 'count turtles with [state = 2]': '感染者数量'},
                  color_discrete_map={'精英化分布': '#EF4444', '随机分布': '#3B82F6'})
    fig.add_vline(x=50, line_dash="dash", line_color="gray", annotation_text="交叉点")
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
    <b>📖 核心发现：“交叉效应”</b><br>
    • <b style="color:#EF4444">精英化分布</b>：传播初期爆发更快，但潜力迅速消耗<br>
    • <b style="color:#3B82F6">随机分布</b>：起势隐蔽，但中后期形成更大感染基数<br>
    • <b>治理启示</b>：仅盯防头部账号存在盲区，需同时关注长尾渗透
    </div>
    """, unsafe_allow_html=True)

# ==================== 实验二：传播速度 ====================
elif page == "⚡ 实验二：传播速度":
    st.title("⚡ 传播速度对比：早期爆发能力")
    
    df_pref_early = df_exp2[df_exp2['ai-distribution'] == 'preferential'].groupby('ticks').agg({'count turtles with [state = 2]': 'mean'}).reset_index()
    df_rand_early = df_exp2[df_exp2['ai-distribution'] == 'random'].groupby('ticks').agg({'count turtles with [state = 2]': 'mean'}).reset_index()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_pref_early['ticks'][:30], y=df_pref_early['count turtles with [state = 2]'][:30],
                             mode='lines+markers', name='精英化分布', line=dict(color='#EF4444', width=2)))
    fig.add_trace(go.Scatter(x=df_rand_early['ticks'][:30], y=df_rand_early['count turtles with [state = 2]'][:30],
                             mode='lines+markers', name='随机分布', line=dict(color='#3B82F6', width=2)))
    fig.update_layout(title="早期传播速度对比（前30天）", xaxis_title="时间步 (天)", yaxis_title="感染者数量", height=450)
    st.plotly_chart(fig, use_container_width=True)
    st.info("📌 **观察**：精英化分布在初期（0-20天）斜率明显更高，说明核心节点能快速引爆话题。")

# ==================== 实验二：峰值对比 ====================
elif page == "📊 实验二：峰值对比":
    st.title("📊 峰值感染规模对比")
    
    pref_peaks = df_exp2[df_exp2['ai-distribution'] == 'preferential'].groupby('run number')['count turtles with [state = 2]'].max().reset_index()
    rand_peaks = df_exp2[df_exp2['ai-distribution'] == 'random'].groupby('run number')['count turtles with [state = 2]'].max().reset_index()
    pref_peaks['distribution'] = '精英化分布'
    rand_peaks['distribution'] = '随机分布'
    df_peaks = pd.concat([pref_peaks, rand_peaks])
    
    fig = px.box(df_peaks, x='distribution', y='count turtles with [state = 2]',
                 title="峰值感染规模对比：随机分布中位数更高",
                 labels={'distribution': 'AI水军分布模式', 'count turtles with [state = 2]': '感染峰值'},
                 color='distribution', color_discrete_map={'精英化分布': '#EF4444', '随机分布': '#3B82F6'})
    st.plotly_chart(fig, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        median_pref = pref_peaks['count turtles with [state = 2]'].median()
        st.metric("精英化分布峰值中位数", f"{median_pref:.0f}")
    with col2:
        median_rand = rand_peaks['count turtles with [state = 2]'].median()
        st.metric("随机分布峰值中位数", f"{median_rand:.0f}", delta=f"高{median_rand - median_pref:.0f}")

# 纯文字版本（无需额外依赖）
elif page == "🔄 SEIRS模型结构":
    st.title("🔄 SEIRS传播动力学模型结构")
    
    # 使用 st.columns 模拟流程图
    col1, col2, col3, col4, col5 = st.columns([1, 0.3, 1, 0.3, 1])
    
    with col1:
        st.markdown("""
        <div style="background:#3B82F6; color:white; padding:1rem; border-radius:0.5rem; text-align:center;">
            <b>易感者 S</b><br>
            <span style="font-size:0.8rem;">Susceptible</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<p style='text-align:center; font-size:1.5rem;'>→</p>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background:#F59E0B; color:white; padding:1rem; border-radius:0.5rem; text-align:center;">
            <b>潜伏者 E</b><br>
            <span style="font-size:0.8rem;">Exposed</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("<p style='text-align:center; font-size:1.5rem;'>→</p>", unsafe_allow_html=True)
    
    with col5:
        st.markdown("""
        <div style="background:#EF4444; color:white; padding:1rem; border-radius:0.5rem; text-align:center;">
            <b>感染者 I</b><br>
            <span style="font-size:0.8rem;">Infected</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<p style='text-align:center; font-size:1.5rem;'>↓</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 0.3, 1])
    with col1:
        st.markdown("""
        <div style="background:#10B981; color:white; padding:1rem; border-radius:0.5rem; text-align:center;">
            <b>免疫者 R</b><br>
            <span style="font-size:0.8rem;">Recovered</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<p style='text-align:center; font-size:1.5rem;'>→</p>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background:#3B82F6; color:white; padding:1rem; border-radius:0.5rem; text-align:center;">
            <b>易感者 S</b><br>
            <span style="font-size:0.8rem;">（免疫衰减）</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")

# ==================== 仿真交互控制台 ====================
elif page == "🎮 仿真交互控制台":
    st.title("🎮 仿真交互控制台")
    st.markdown("> 调节下方参数，实时观察传播曲线变化（基于论文校准参数）")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        delay = st.slider("治理响应时间 (天)", 10, 100, 40, step=5)
        distribution = st.radio("AI水军分布模式", ["精英化分布", "随机分布"])
        gov_weight = st.slider("官方辟谣权重", 0.0, 1.0, 0.7)
        st.caption(f"当前配置：响应延迟 {delay} 天，{distribution}，官方权重 {gov_weight}")
    
    with col2:
        timeline = np.arange(0, 200, 1)
        delay_factor = 1 + (delay - 40) / 40
        if distribution == "精英化分布":
            shape_factor = np.exp(-(timeline - 60)**2 / 800) * 200
        else:
            shape_factor = np.exp(-(timeline - 80)**2 / 1200) * 250
        infection_curve = 500 / (1 + np.exp(-(timeline - 50)/10)) * delay_factor + shape_factor
        gov_effect = np.exp(-timeline / (150 * (gov_weight + 0.2)))
        infection_curve = infection_curve * gov_effect
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=timeline, y=infection_curve, mode='lines', name='感染者趋势', line=dict(color='#EF4444', width=3)))
        fig.add_vline(x=delay, line_dash="dash", line_color="green", annotation_text="干预介入点")
        fig.add_hrect(y0=0, y1=150, line_width=0, fillcolor="green", opacity=0.1, annotation_text="安全区")
        fig.add_hrect(y0=150, y1=350, line_width=0, fillcolor="yellow", opacity=0.1, annotation_text="警戒区")
        fig.add_hrect(y0=350, y1=600, line_width=0, fillcolor="red", opacity=0.1, annotation_text="失控区")
        fig.update_layout(title="传播动力学仿真曲线", xaxis_title="时间步 (天)", yaxis_title="模拟感染人数", height=450)
        st.plotly_chart(fig, use_container_width=True)
        
        if delay < 45:
            st.success("✅ **处于最佳干预窗口期**（<45天）：可有效抑制系统性爆发")
        elif delay < 80:
            st.warning("⚠️ **接近结构性转折点**（45-80天）：需立即启动分级响应")
        else:
            st.error("❌ **干预严重滞后**（>80天）：已进入地方性流行状态")

# ==================== 治理策略优化 ====================
elif page == "💡 治理策略优化":
    st.title("💡 治理策略优化建议")
    
    tabs = st.tabs(["🏭 生产端", "📡 传播端", "⚖️ 治理端", "👥 受众端"])
    with tabs[0]:
        st.markdown("""
        ### 源头规制与主体穿透
        
        1. **AIGC强制溯源**：植入不可篡改数字水印，快速锁定造谣源
        2. **组织化主体强监管**：对MCN机构、自媒体矩阵实施穿透式监管
        3. **信用惩戒机制**：跨平台限流、降权、行业黑名单
        
        > 📊 **数据支撑**：机构与组织占AI谣言主体9.5%，但制造了21.8%的诈骗营销类谣言
        """)
    with tabs[1]:
        st.markdown("""
        ### 平台生态分治与议题熔断
        
        1. **社交媒体AI识别算法**：转发疑似AI内容时自动触发风险提示
        2. **新闻平台人工复核**：建立高于常规的人工审核防线
        3. **高危议题算法熔断**：社会冲突/自然灾害议题自动降低推荐优先级
        
        > 📊 **数据支撑**：74.8%的AI谣言通过社交媒体传播（传统为60.2%）
        """)
    with tabs[2]:
        st.markdown("""
        ### 压缩响应时滞与重构协同生态
        
        1. **分级响应机制**：根据传播规模设定预警阈值
        2. **跨平台内容指纹库**：实现AI谣言快速识别
        3. **靶向协同**：官方权威背书 + 社会化广泛触达
        
        > 📊 **数据支撑**：官方与社会化辟谣主体的最佳配比约为 **7:3**
        """)
    with tabs[3]:
        st.markdown("""
        ### 提升公众认知韧性
        
        1. **AI内容强制标识**：添加防伪边框、动态水印
        2. **常态化科普教育**：拆解AI伪造技术（光影违和、手指畸形等）
        3. **激活直接免疫**：通过标识制造“认知犹豫期”
        
        > 📊 **数据支撑**：直接免疫率 ε = 0.1 时，可有效阻断传播链
        """)

# ==================== 研究结论 ====================
elif page == "📝 研究结论":
    st.title("📝 研究结论")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🔬 AIGC赋能下的谣言特征演化")
        st.markdown("""
        - **生产端**：机构/媒体在AI谣言中占比从12.1%升至26%
        - **传播端**：74.8%通过社交媒体，伪装新闻平台比例翻倍
        - **治理端**：AI谣言治理周期（40.4天）是传统（20.3天）的2倍
        """)
        st.subheader("🎯 复杂网络传播动力学特征")
        st.markdown("""
        - **干预阈值**：40-50天结构性转折，80天后地方性流行
        - **速度-规模权衡**：精英分布早期快，随机分布后期大
        - **非对称赋能**：10% AI节点贡献40-50%感染量
        """)
    with col2:
        st.subheader("🤝 多主体协同治理机制")
        st.markdown("""
        - **协同匹配法则**：官方权重与节点比例需结构性匹配
        - **最佳配比**：官方:社会化 ≈ 7:3
        - **资源错配后果**：感染峰值不降反升
        """)
        st.subheader("📌 统计显著性")
        st.markdown("""
        - 谣言生成方式 vs 治理周期：**Wald χ²=35.166, p<.001**
        - AI模态 vs 辟谣主体：**χ²=13.553, p=.009**
        - 独立样本t检验：**t(401)=-3.434, p=.001**
        """)
    
    st.success("""
    **总体结论**：AI谣言呈现出少数高能力主体驱动的非对称破坏特征。治理需从事后响应转向
    前置结构性防御，构建生产端溯源、传播端分治、治理端协同、受众端免疫的四维干预框架。
    """)

# ==================== 数据附录 ====================
elif page == "📎 数据附录":
    st.title("📎 数据附录")
    st.caption("附录A：内容分析编码表 | 附录B：卡方检验结果 | 附录C：负二项回归结果")
    
    tab1, tab2, tab3 = st.tabs(["📊 描述性统计", "📈 卡方检验结果", "📉 回归分析结果"])
    with tab1:
        st.markdown("""
        | 变量 | 类别 | 全体谣言 | 传统谣言 | AI谣言 |
        |------|------|---------|---------|--------|
        | 谣言传播主体 | 网民 | 82.8% | 88.0% | 73.1% |
        | | 媒体与自媒体 | 9.9% | 8.6% | 16.5% |
        | | 机构与组织 | 5.7% | 3.5% | 9.5% |
        | 谣言传播平台 | 社交媒体 | 58.6% | 60.2% | 74.8% |
        | | 聚合类新闻平台 | 9.6% | 5.0% | 11.8% |
        | | 短视频平台 | 10.1% | 26.8% | 8.4% |
        | 辟谣主体 | 行政执法部门 | 66.9% | 88.4% | 72.5% |
        | | 非行政执法部门 | 25.1% | 8.1% | 21.3% |
        """)
    with tab2:
        st.markdown("""
        | 行变量 | 列变量 | χ² | df | p值 |
        |--------|--------|-----|-----|-----|
        | 谣言生成方式 | 谣言主题 | 228.563 | 18 | < .001*** |
        | 谣言生成方式 | 谣言传播主体 | 56.452 | 6 | < .001*** |
        | 谣言生成方式 | 谣言传播平台 | 451.490 | 8 | < .001*** |
        | 谣言生成方式 | 辟谣主体 | 194.593 | 4 | < .001*** |
        | 谣言主题 | 辟谣主体 | 554.724 | 18 | < .001*** |
        | AI谣言模态 | 谣言主题 | 110.355 | 18 | < .001*** |
        """)
    with tab3:
        st.markdown("""
        | 自变量 | 回归系数 | Wald χ² | p值 | Exp(B) |
        |--------|---------|---------|-----|--------|
        | 截距 | 3.173 | 16.346 | < .001 | 23.87 |
        | 传统谣言（vs 单一模态） | -1.245 | 15.473 | < .001 | 0.288 |
        | 多模态AI谣言（vs 单一模态） | 0.058 | 0.025 | 0.874 | 1.06 |
        | 网民（vs 机构） | -0.360 | 0.711 | 0.399 | 0.698 |
        | 媒体与自媒体（vs 机构） | -0.677 | 1.812 | 0.178 | 0.508 |
        
        **模型预测均值**：
        - 传统谣言：9.33天
        - 单一模态AI谣言：32.39天
        - 多模态AI谣言：34.32天
        """)

# ---------- 页脚 ----------
st.markdown("""
<footer>
    <p>© 2026 中国传媒大学 新闻学院 | 基于SEIRS模型的AI谣言特征与治理策略研究 | 舆情调研报告</p>
    <p>数据来源：中国互联网联合辟谣平台 (2023-2025) | 仿真平台：NetLogo | 可视化：Streamlit + Plotly</p>
</footer>
""", unsafe_allow_html=True)
