import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np

st.set_page_config(
    page_title="남성 선케어 분석 대시보드",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.metric-card {
    background: #f8f9fa;
    border-radius: 10px;
    padding: 16px 20px;
    border-left: 4px solid #4361EE;
}
.pill {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 500;
    margin: 2px;
}
.finding-box {
    background: #f0fdf4;
    border-left: 4px solid #16a34a;
    border-radius: 0 8px 8px 0;
    padding: 12px 16px;
    margin-bottom: 10px;
}
.warning-box {
    background: #fffbeb;
    border-left: 4px solid #d97706;
    border-radius: 0 8px 8px 0;
    padding: 12px 16px;
    margin-bottom: 10px;
}
.product-header {
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 4px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ☀️ 남성 선케어 분석")
    st.markdown("**올리브영 · 무신사 · 화해**")
    st.markdown("---")
    page = st.radio(
        "섹션 이동",
        [
            "📊 프로젝트 개요",
            "📁 데이터 구성",
            "👥 7인 방법론",
            "🔍 핵심 발견",
            "📈 순위 예측 모델",
            "🧪 성분 분석",
            "🎯 4개 제품 진단",
            "🗺️ 전략 우선순위",
            "📝 리뷰 상세 분석",
            "💰 할인·프로모션 전략",
            "📋 전략 보고서 구조",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption("7인 EDA 통합 분석 · 2026년 3월")

COLOR_PURPLE = "#534AB7"
COLOR_CORAL  = "#993C1D"
COLOR_TEAL   = "#0F6E56"
COLOR_AMBER  = "#BA7517"
COLOR_GREEN  = "#16a34a"
COLOR_GRAY   = "#6b7280"

if page == "📊 프로젝트 개요":
    st.title("📊 프로젝트 개요")
    st.caption("올리브영·무신사·화해 3개 플랫폼 남성 선케어 카테고리 EDA — 7인 독립 분석 후 통합")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("분석 참여 인원", "7명", "독립 분석 후 통합")
    with c2:
        st.metric("총 분석 리뷰", "37,685건", "올리브영 + 무신사")
    with c3:
        st.metric("분석 제품 수", "480개", "올리브영 전수")
    with c4:
        st.metric("커버 플랫폼", "3개", "OY · 무신사 · 화해")

    st.markdown("---")
    st.subheader("분석 목적 및 공통 전제")

    col_l, col_r = st.columns(2)
    with col_l:
        st.markdown("""
        <div class="finding-box">
        <b>분석 목적</b><br>
        올리브영·무신사 남성 선케어 카테고리에서 <b>"현재 순위는 낮지만 마케팅 개입 시 성장 가능성이 높은 제품"</b>을
        데이터로 발굴하고, 플랫폼별 순위 상승 전략을 도출한다.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="finding-box">
        <b>공통 전제 (7인 동시 검증)</b><br>
        품질(평점)과 순위는 통계적으로 무상관. 순위를 결정하는 것은 노출·마케팅 변수다.
        </div>
        """, unsafe_allow_html=True)

    with col_r:
        analysts = {
            "종*": {"유형": "통계 엄밀", "특기": "성분 분석·시계열", "색": COLOR_PURPLE},
            "민*": {"유형": "3플랫폼 교차", "특기": "스코어링 모델", "색": COLOR_TEAL},
            "가*": {"유형": "Gap 분석", "특기": "텍스트 마이닝", "색": COLOR_AMBER},
            "형*": {"유형": "채널 분석", "특기": "Transfer Efficiency", "색": COLOR_CORAL},
            "윤*": {"유형": "ML 파이프라인", "특기": "RF+SHAP+회귀", "색": "#185FA5"},
            "영*": {"유형": "전수 분석", "특기": "480개 분위수", "색": "#854F0B"},
            "재*": {"유형": "제형 특화", "특기": "크림 Rank Gap", "색": "#3C3489"},
        }
        rows = []
        for name, info in analysts.items():
            rows.append({"팀원": name, "분석 유형": info["유형"], "핵심 특기": info["특기"]})
        df_analysts = pd.DataFrame(rows)
        st.dataframe(df_analysts, use_container_width=True, hide_index=True)

elif page == "📁 데이터 구성":
    st.title("📁 데이터 구성")
    st.caption("3개 플랫폼 데이터 규모 및 주요 변수")

    tab1, tab2, tab3 = st.tabs(["올리브영", "무신사", "화해"])

    with tab1:
        c1, c2, c3 = st.columns(3)
        c1.metric("판매 순위 제품", "42개 (표준) / 480개 (전수)")
        c2.metric("수집 리뷰", "10,769건")
        c3.metric("성분 데이터", "42개 전성분")
        st.markdown("---")
        data_oy = {
            "지표": ["평균 판매가", "중앙값 판매가", "최저가", "최고가", "평균 평점", "5점 비율", "평균 할인율"],
            "값": ["23,739원", "21,280원", "9,980원", "92,000원", "4.866점", "79%", "0.6%"],
            "비고": ["우편향 분포", "시장 중심점", "다슈 제품", "랩시리즈 이상치", "Ceiling Effect", "생존자 편향 주의", "정가 신뢰 기반 시장"],
        }
        st.dataframe(pd.DataFrame(data_oy), use_container_width=True, hide_index=True)

        fig_price = go.Figure()
        price_bins = ["~1.5만", "1.5~2만", "2~2.5만", "2.5~3.5만", "3.5만+"]
        counts = [4, 13, 18, 3, 4]
        colors_price = ["#B5D4F4", "#85B7EB", "#378ADD", "#185FA5", "#0C447C"]
        fig_price.add_trace(go.Bar(
            x=price_bins, y=counts,
            marker_color=colors_price,
            text=[f"{c}개 ({round(c/42*100)}%)" for c in counts],
            textposition="outside",
        ))
        fig_price.update_layout(
            title="올리브영 가격 티어별 제품 분포",
            xaxis_title="가격 구간", yaxis_title="제품 수",
            height=320, margin=dict(t=50, b=40),
            showlegend=False,
        )
        st.plotly_chart(fig_price, use_container_width=True)

    with tab2:
        c1, c2, c3 = st.columns(3)
        c1.metric("전체 제품", "1,190개")
        c2.metric("분석 대상", "168개 (A/B/C 레이어)")
        c3.metric("수집 리뷰", "26,916건")
        st.markdown("---")

        layer_data = {
            "레이어": ["A_top50", "B_oliveyoung_cross", "C_potential"],
            "제품 수": [50, 60, 58],
            "리뷰 수": [19279, 2674, 4963],
            "평균 가격": [22616, 26934, 19935],
            "평균 할인율": ["29.1%", "24.2%", "27.6%"],
            "평균 리뷰 수": [748.7, 71.1, 136.3],
            "평균 평점": [96.6, 82.6, 97.8],
        }
        st.dataframe(pd.DataFrame(layer_data), use_container_width=True, hide_index=True)

        fig_layer = go.Figure()
        layers = ["A_top50", "B_cross", "C_potential"]
        review_counts = [748.7, 71.1, 136.3]
        scores = [96.6, 82.6, 97.8]
        fig_layer.add_trace(go.Bar(
            name="평균 리뷰 수",
            x=layers, y=review_counts,
            marker_color=[COLOR_PURPLE, COLOR_GRAY, COLOR_TEAL],
            yaxis="y",
            text=[f"{v:.0f}건" for v in review_counts],
            textposition="outside",
        ))
        fig_layer.add_trace(go.Scatter(
            name="평균 리뷰 점수",
            x=layers, y=scores,
            mode="lines+markers+text",
            marker=dict(size=10, color=COLOR_CORAL),
            line=dict(color=COLOR_CORAL, width=2),
            yaxis="y2",
            text=[f"{v:.1f}" for v in scores],
            textposition="top center",
        ))
        fig_layer.update_layout(
            title="레이어별 리뷰 수 vs 리뷰 점수",
            yaxis=dict(title="평균 리뷰 수"),
            yaxis2=dict(title="평균 리뷰 점수", overlaying="y", side="right", range=[75, 105]),
            height=340, legend=dict(orientation="h", y=-0.2),
            margin=dict(t=50),
        )
        st.plotly_chart(fig_layer, use_container_width=True)

    with tab3:
        c1, c2, c3 = st.columns(3)
        c1.metric("분석 제품", "30개 (크림 제형)")
        c2.metric("활용 목적", "성분·평점 교차검증")
        c3.metric("리뷰 기준", "10건 이상")
        st.markdown("""
        <div class="warning-box">
        화해 데이터는 재*가 단독 수집·활용. 성분 기반 소비자 검증 플랫폼으로,
        UV 차단 성분 1개 이상 포함 여부를 필터 기준으로 적용했습니다.
        </div>
        """, unsafe_allow_html=True)

elif page == "👥 7인 방법론":
    st.title("👥 7인 분석 방법론")
    st.caption("독립적으로 진행된 7인의 분석 기법과 핵심 기여")

    analysts_detail = [
        {
            "name": "종*", "type": "통계 기반 EDA + 실행 전략서", "color": COLOR_PURPLE,
            "methods": ["T-test", "Mann-Whitney U", "Shapiro-Wilk", "Spearman 상관", "성분 이진 변수화", "시계열 분석"],
            "data": "OY 24,769건 + 무신사 12,700건 + 성분 42개",
            "key": "리뷰 성장률 +72.2% 발굴. 향료 포함 확인 → 무향 마케팅 불가 교차검증. 7개 지표 스코어링.",
            "limit": "스코어링 가중치 선정 근거 미명시",
        },
        {
            "name": "민*", "type": "3플랫폼 교차 스코어링", "color": COLOR_TEAL,
            "methods": ["가중 스코어링 모델", "플랫폼 격차 지표", "리뷰 감성 점수", "OY·무신사·화해 교차"],
            "data": "OY + 무신사 + 화해 3플랫폼 교차",
            "key": "Score = 평점×0.3 + 리뷰성장성×0.3 + 플랫폼갭×0.2 + 감성점수×0.2. 제품력 검증됐지만 OY 미노출 상품 탐색.",
            "limit": "가중치 근거 별도 문서 분산",
        },
        {
            "name": "가*", "type": "플랫폼 Gap + 텍스트 마이닝", "color": COLOR_AMBER,
            "methods": ["텍스트 마이닝 빈도 분석", "플랫폼 Gap 비교", "리뷰 키워드 비교"],
            "data": "OY + 무신사 상하위 각 5개 표본",
            "key": "리뷰 수 60배 격차 발굴. 정가 신뢰 vs 트래픽 경쟁 플랫폼 구조 차이 도출. 3타겟 추천.",
            "limit": "통계 검증 없는 정성 분석",
        },
        {
            "name": "형*", "type": "채널 전이 효율 분석", "color": COLOR_CORAL,
            "methods": ["Transfer Efficiency", "Gap Score", "누적 리뷰 가속도", "TF-IDF (간이)"],
            "data": "비레디 2개 상품 (OY + 무신사)",
            "key": "Transfer Efficiency(67.2 vs 158), 리뷰 추천수 97:3 격차 발굴. 플랫폼 전이 손실 정량화.",
            "limit": "샘플 N=2 일반화 불가",
        },
        {
            "name": "윤*", "type": "크로스플랫폼 ML 파이프라인", "color": "#185FA5",
            "methods": ["TF-IDF", "KMeans Centroid", "Pseudo-label RF", "SHAP", "ANOVA", "Mann-Whitney", "로그 회귀 역산"],
            "data": "OY 10,769건 + 무신사 26,916건 (총 37,685건)",
            "key": "CV F1=0.871. rank=-108.4×log(review)+724.7 (r=-0.666). is_first_review SHAP 1위. 3트랙 포트폴리오 전략.",
            "limit": "SHAP 인과 해석 주의 / ROI 낙관적 가정",
        },
        {
            "name": "영*", "type": "OY 480개 전수 분석 + 3유형 분류", "color": "#854F0B",
            "methods": ["분위수 분석 (25% Quartile)", "3유형 분류 (리뷰부족·저평가·가격저항)", "크로스플랫폼 검증"],
            "data": "OY 전체 480개 + 무신사·화해 교차",
            "key": "42개 표본 한계 극복. USP 불명확형 제외 후 전략 가능 8개 타겟 발굴. 유이크 단독 발굴.",
            "limit": "스코어링 기준 미명문화 / 통계 검정 미포함",
        },
        {
            "name": "재*", "type": "크림 제형 특화 + Rank Gap 전략", "color": "#3C3489",
            "methods": ["Mann-Whitney U", "Cohen's d", "Rank Gap 정량화", "키워드 사전 패턴매칭"],
            "data": "크림 제형 152개 · 리뷰 23,981건 (OY+무신사+화해)",
            "key": "Rank Gap +14(비레디 최대). 더블기획→단품 전환 전략. 3단계 시나리오 순위 예측. Cohen's d로 소표본 한계 명시.",
            "limit": "화해 데이터 통합 분석 미활용",
        },
    ]

    for a in analysts_detail:
        with st.expander(f"**{a['name']}** — {a['type']}", expanded=False):
            c1, c2 = st.columns([2, 1])
            with c1:
                st.markdown(f"**핵심 기여**")
                st.markdown(f"<div class='finding-box'>{a['key']}</div>", unsafe_allow_html=True)
                st.markdown(f"**데이터:** {a['data']}")
                st.markdown(f"**보완점:** {a['limit']}")
            with c2:
                st.markdown("**적용 방법론**")
                for m in a["methods"]:
                    st.markdown(f"- {m}")

elif page == "🔍 핵심 발견":
    st.title("🔍 7인 공통 핵심 발견")
    st.caption("독립적으로 진행된 7개 분석이 동시에 수렴한 결론")

    st.subheader("발견 1. 평점과 순위는 통계적으로 무상관")
    c1, c2, c3 = st.columns(3)
    c1.metric("종* Mann-Whitney p값", "0.097", "비유의 (비유의 = 차이 없음)")
    c2.metric("재* Mann-Whitney p값", "0.3836", "비유의")
    c3.metric("윤* ANOVA", "C군 97.8 > A군 96.6", "F=43.6, p<0.001")

    fig_rating = go.Figure()
    groups = ["상위군 (A)", "하위군 (C)"]
    ratings = [4.847, 4.920]
    fig_rating.add_trace(go.Bar(
        x=groups, y=ratings,
        marker_color=[COLOR_PURPLE, COLOR_TEAL],
        text=[f"{v:.3f}" for v in ratings],
        textposition="outside",
        width=0.4,
    ))
    fig_rating.update_layout(
        title="상위군 vs 하위군 평균 평점 비교",
        yaxis=dict(range=[4.7, 5.0], title="평균 평점"),
        height=280, margin=dict(t=50),
    )
    st.plotly_chart(fig_rating, use_container_width=True)

    st.markdown("---")
    st.subheader("발견 2. 리뷰 볼륨이 순위를 결정한다 — ANOVA F=43.6")

    c1, c2 = st.columns(2)
    with c1:
        review_data = {"레이어": ["A_top50", "B_cross", "C_potential"],
                       "평균 리뷰 수": [748.7, 71.1, 136.3]}
        fig_rv = go.Figure(go.Bar(
            x=review_data["레이어"], y=review_data["평균 리뷰 수"],
            marker_color=[COLOR_PURPLE, COLOR_GRAY, COLOR_TEAL],
            text=[f"{v:.0f}건" for v in review_data["평균 리뷰 수"]],
            textposition="outside",
        ))
        fig_rv.update_layout(title="레이어별 평균 리뷰 수", height=280, margin=dict(t=50))
        st.plotly_chart(fig_rv, use_container_width=True)
    with c2:
        st.markdown("""
        <div class="finding-box">
        <b>ANOVA 검정 결과</b><br>
        리뷰수 ~ Layer: F=43.600, p&lt;0.0001<br>
        3개 레이어 중 리뷰 수가 순위를 가장 강하게 구분하는 변수
        </div>
        <div class="finding-box">
        <b>로그 회귀 역산 (윤*)</b><br>
        rank = -108.4 × log(review) + 724.7<br>
        r = -0.666 / R² = 0.443<br>
        리뷰 수 단독으로 순위 변동의 44% 설명
        </div>
        <div class="finding-box">
        <b>올리브영 추정 임계점 (종*)</b><br>
        50건 → 기본 노출 시작<br>
        200건 → TOP15~20<br>
        500건 → TOP10
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("발견 3. 플랫폼은 구조적으로 다른 두 시장이다")

    comp_data = {
        "항목": ["평균 할인율", "브랜드 수", "1위 브랜드", "가격 구조", "소비자 언어"],
        "올리브영": ["0.6%", "25개", "오브제 (6 SKU)", "정가 신뢰 기반", "보송·유분 조절 (10.9%)"],
        "무신사": ["29.1% (A군)", "92개", "닥터지", "쿠폰·할인 경쟁", "발림성 (16.6%)"],
    }
    st.dataframe(pd.DataFrame(comp_data), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("발견 4. 남성 선케어 핵심 구매 기준 순서")
    keywords = ["발림성", "촉촉함", "뽀송함", "가성비", "자외선 차단", "눈시림 없음"]
    vals = [100, 82, 71, 58, 45, 38]
    fig_kw = go.Figure(go.Bar(
        x=vals, y=keywords, orientation="h",
        marker_color=[COLOR_TEAL if i < 3 else COLOR_GRAY for i in range(len(keywords))],
        text=[f"{v}" for v in vals], textposition="outside",
    ))
    fig_kw.update_layout(title="상위권 리뷰 키워드 상대 중요도 (재* 2,049건 분석 기반)",
                         height=300, margin=dict(t=50), xaxis_title="상대 중요도")
    st.plotly_chart(fig_kw, use_container_width=True)

elif page == "📈 순위 예측 모델":
    st.title("📈 순위 예측 모델")
    st.caption("윤*의 로그 회귀 역산 공식 — rank = -108.4 × log(review_count) + 724.7")

    c1, c2, c3 = st.columns(3)
    c1.metric("상관계수 r", "-0.666", "강한 음의 상관")
    c2.metric("결정계수 R²", "0.443", "리뷰 수가 순위 변동 44% 설명")
    c3.metric("유의성 p값", "< 0.001", "통계적으로 유의")

    st.markdown("---")
    st.subheader("리뷰 수 → 예측 순위 시뮬레이터")

    review_input = st.slider("리뷰 수 설정", min_value=10, max_value=1200, value=40, step=10)
    predicted_rank = max(1, round(-108.4 * np.log(review_input) + 724.7))
    st.markdown(f"### 리뷰 **{review_input}건** → 예상 순위 **약 {predicted_rank}위**")

    reviews = np.arange(10, 1201, 10)
    ranks = np.maximum(1, -108.4 * np.log(reviews) + 724.7)

    fig_reg = go.Figure()
    fig_reg.add_trace(go.Scatter(
        x=reviews, y=ranks,
        mode="lines", name="예측 순위",
        line=dict(color=COLOR_TEAL, width=2.5),
        fill="tozeroy", fillcolor="rgba(15,110,86,0.08)",
    ))
    fig_reg.add_trace(go.Scatter(
        x=[review_input], y=[predicted_rank],
        mode="markers+text", name="현재 설정값",
        marker=dict(size=14, color=COLOR_CORAL, symbol="diamond"),
        text=[f"  리뷰 {review_input}건\n  → {predicted_rank}위"],
        textposition="middle right",
    ))
    milestone_reviews = [40, 100, 220, 504, 850]
    milestone_labels = ["현재(스킨1004)", "TOP225", "TOP100", "TOP50", "TOP30"]
    milestone_ranks = [max(1, round(-108.4 * np.log(r) + 724.7)) for r in milestone_reviews]
    fig_reg.add_trace(go.Scatter(
        x=milestone_reviews, y=milestone_ranks,
        mode="markers+text",
        marker=dict(size=9, color=COLOR_PURPLE),
        text=milestone_labels,
        textposition="top center",
        name="주요 임계점",
    ))
    fig_reg.update_layout(
        title="리뷰 수 vs 예측 순위 (로그 회귀)", height=420,
        xaxis_title="리뷰 수 (건)", yaxis_title="예측 순위",
        yaxis=dict(autorange="reversed"),
        legend=dict(orientation="h", y=-0.2),
        margin=dict(t=50),
    )
    st.plotly_chart(fig_reg, use_container_width=True)

    st.markdown("---")
    st.subheader("임계점별 목표 리뷰 수")
    milestone_data = {
        "목표 순위": ["TOP200", "TOP100", "TOP50", "TOP30", "TOP10"],
        "필요 리뷰 수": [80, 220, 504, 850, 1900],
        "현재(40건) 대비": ["×2", "×5.5", "×12.6", "×21.3", "×47.5"],
        "캠페인 개입 시 예상 기간": ["M1", "M3", "M6", "M9", "M18+"],
    }
    st.dataframe(pd.DataFrame(milestone_data), use_container_width=True, hide_index=True)

elif page == "🧪 성분 분석":
    st.title("🧪 성분 분석")
    st.caption("종* + 윤* — 올리브영 42개 제품 전성분 파싱 및 이진 변수화")

    st.subheader("상위권 vs 하위권 성분 비율 비교")
    ingredients = ["유기자차", "실리카", "마데카소사이드", "향료", "변성알코올", "무기자차(징크)"]
    upper = [73, 53, 20, 33, 13, 40]
    lower = [45, 36, 5, 59, 27, 45]
    diff = [u - l for u, l in zip(upper, lower)]

    fig_ing = go.Figure()
    fig_ing.add_trace(go.Bar(name="상위군 (1~15위)", x=ingredients, y=upper,
                             marker_color=COLOR_PURPLE, opacity=0.9))
    fig_ing.add_trace(go.Bar(name="하위군 (21~42위)", x=ingredients, y=lower,
                             marker_color=COLOR_GRAY, opacity=0.9))
    fig_ing.update_layout(
        barmode="group", title="성분 카테고리별 포함 비율 (%)",
        yaxis_title="포함 비율 (%)", height=380,
        legend=dict(orientation="h", y=-0.2), margin=dict(t=50),
    )
    st.plotly_chart(fig_ing, use_container_width=True)

    st.subheader("격차 분석 — 상위군이 유리한 성분 vs 불리한 성분")
    fig_diff = go.Figure(go.Bar(
        x=ingredients, y=diff,
        marker_color=[COLOR_TEAL if d > 0 else COLOR_CORAL for d in diff],
        text=[f"{'+' if d>0 else ''}{d}%p" for d in diff],
        textposition="outside",
    ))
    fig_diff.add_hline(y=0, line_dash="dash", line_color="gray")
    fig_diff.update_layout(
        title="상위군 - 하위군 포함 비율 격차 (%p)",
        height=320, margin=dict(t=50), yaxis_title="%p 차이",
    )
    st.plotly_chart(fig_diff, use_container_width=True)

    st.markdown("---")
    st.subheader("UV 차단 성분 시장 현황 (올리브영 기준)")
    uv_data = {
        "성분명": ["DHHB (디에칠아미노)", "EHT (에칠헥실트리아존)", "Tinosorb S", "Polysilicone-15",
                   "Homosalate", "Octocrylene", "Zinc Oxide (무기자차)"],
        "유형": ["화학적", "화학적", "화학적", "화학적", "화학적", "화학적", "물리적"],
        "사용 제품 수": [30, 24, 24, 13, 12, 7, 6],
        "점유율": ["71.4% ★", "57.1%", "57.1%", "31.0%", "28.6%", "16.7%", "14.3%"],
        "특성": ["UV-A 장파장 표준", "UV-B 광안정성", "UV-A/B 복합", "UV-B+발림성 개선",
                 "UV-B 저점도", "UV-B/A2", "전파장 저자극"],
    }
    st.dataframe(pd.DataFrame(uv_data), use_container_width=True, hide_index=True)
    st.caption("화학적 차단제 중심(85.7%) 시장 — DHHB+Tinosorb S 조합이 사실상 표준")

elif page == "🎯 4개 제품 진단":
    st.title("🎯 4개 제품 진단 스코어카드")
    st.caption("실패 유형별 분류 및 처방")

    products = {
        "무슈제이": {
            "type": "성장 모멘텀형",
            "color": COLOR_PURPLE,
            "rank_oy": 22, "rank_m": None,
            "rating": 4.95, "reviews": 661,
            "price": 22900,
            "key_metric": "+72.2% 리뷰 성장률",
            "verified_by": "종*(1위) · 민*(2위) — 7인 중 최강 다중 검증",
            "diagnosis": "전체 하위군 중 유일하게 현재 성장 중. 성장 모멘텀이 있는 제품에 투자하는 것이 가장 효율적.",
            "prescription": "리뷰 800건 → 알고리즘 임계점 돌파 → TOP10 진입",
            "risk": "향료·에탄올 포함 → 무향 마케팅 표현 금지",
            "priority": "1순위 — 즉시 투자",
            "metrics": {"리뷰 성장률": 72.2, "평점 (×20)": 99, "리뷰 수 달성률": 88, "가격 적합성": 78},
        },
        "비레디 스웻프루프": {
            "type": "채널 미매칭형",
            "color": COLOR_CORAL,
            "rank_oy": 31, "rank_m": 17,
            "rating": 4.93, "reviews": 175,
            "price": 21800,
            "key_metric": "Rank Gap +14 (하위권 최대)",
            "verified_by": "형* · 재* · 윤* · 가* — 4인 언급 (최다)",
            "diagnosis": "무신사 17위 제품력이 OY에서 31위. 더블기획 노출 구조와 채널 언어 불일치가 원인.",
            "prescription": "단품(21,800원) 대표 노출 전환 + 아웃도어 포지셔닝 리프레임",
            "risk": "포지셔닝 리프레임 없이 리뷰만 집중하면 채널 불일치 지속",
            "priority": "2순위 — 최단기 성과 (3개월)",
            "metrics": {"Rank Gap": 100, "무신사 평점": 99, "브랜드 레버리지": 90, "Transfer Efficiency": 67},
        },
        "스킨1004 선스틱": {
            "type": "리뷰 부족형",
            "color": COLOR_TEAL,
            "rank_oy": None, "rank_m": 220,
            "rating": 4.90, "reviews": 40,
            "price": 17000,
            "key_metric": "TOP50 예측확률 0.551 (C군 최고)",
            "verified_by": "윤* ML 모델 검증 — C군 59개 중 1위",
            "diagnosis": "품질 지표 전항목 TOP50 상회. 리뷰 40건이 유일한 병목. 리뷰 부족형 전형.",
            "prescription": "리뷰 200건 → TOP100 / 504건 → TOP50 (로그 회귀 역산)",
            "risk": "단일 채널(무신사) 의존 구조 / 올리브영 미진입",
            "priority": "3순위 — 중기 투자 (6개월)",
            "metrics": {"TOP50 예측확률": 98, "무자극 점수 순위": 100, "평점": 98, "리뷰 달성률": 5},
        },
        "유이크 톤업 선크림": {
            "type": "채널 미최적화형",
            "color": COLOR_AMBER,
            "rank_oy": 445, "rank_m": 53,
            "rating": None, "reviews": None,
            "price": 27000,
            "key_metric": "OY 445위 vs 무신사 53·79위",
            "verified_by": "영* 단독 발굴 — 480개 전수 분석에서만 포착",
            "diagnosis": "무신사에서 브랜드 검증 완료. OY에서만 445위. 채널 단독 최적화 미흡이 원인.",
            "prescription": "OY 상세페이지 키워드 이식 + 체험단 시딩",
            "risk": "445위 원인 불명확 — 추가 검증(알고리즘 페널티 등) 선행 필요",
            "priority": "4순위 — 추가 검증 필요",
            "metrics": {"타 플랫폼 검증": 90, "가격 경쟁력": 65, "다중 검증": 20, "원인 명확성": 30},
        },
    }

    selected = st.selectbox("제품 선택", list(products.keys()))
    p = products[selected]

    c1, c2, c3 = st.columns([1, 1, 1])
    if p["rank_oy"]:
        c1.metric("올리브영 순위", f"{p['rank_oy']}위")
    if p["rank_m"]:
        c2.metric("무신사 순위", f"{p['rank_m']}위")
    if p["rating"]:
        c3.metric("평점", f"{p['rating']:.2f}")

    st.markdown(f"**실패 유형:** `{p['type']}`")
    st.markdown(f"**핵심 지표:** {p['key_metric']}")
    st.markdown(f"**검증 출처:** {p['verified_by']}")

    st.markdown(f"<div class='finding-box'><b>진단</b><br>{p['diagnosis']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='finding-box'><b>처방</b><br>{p['prescription']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='warning-box'><b>리스크</b><br>{p['risk']}</div>", unsafe_allow_html=True)
    st.success(p["priority"])

    st.markdown("---")
    st.subheader("지표 레이더 차트")
    categories = list(p["metrics"].keys())
    values = list(p["metrics"].values())
    categories_closed = categories + [categories[0]]
    values_closed = values + [values[0]]

    fig_radar = go.Figure(go.Scatterpolar(
        r=values_closed, theta=categories_closed,
        fill="toself", fillcolor=f"rgba{tuple(int(p['color'].lstrip('#')[i:i+2], 16) for i in (0, 2, 4)) + (0.25,)}",
        line=dict(color=p["color"], width=2),
        name=selected,
    ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        height=360, margin=dict(t=30),
    )
    st.plotly_chart(fig_radar, use_container_width=True)

elif page == "🗺️ 전략 우선순위":
    st.title("🗺️ 전략 투자 우선순위 매트릭스")
    st.caption("X축: 실행 속도 / Y축: 기대 효과 / 원 크기: 다중 검증 강도")

    fig_mat = go.Figure()
    prod_data = [
        {"name": "무슈제이", "x": 85, "y": 88, "size": 50, "color": COLOR_PURPLE, "label": "1순위"},
        {"name": "비레디 스웻프루프", "x": 95, "y": 82, "size": 38, "color": COLOR_CORAL, "label": "2순위"},
        {"name": "스킨1004 선스틱", "x": 55, "y": 90, "size": 28, "color": COLOR_TEAL, "label": "3순위"},
        {"name": "유이크 톤업", "x": 48, "y": 60, "size": 18, "color": COLOR_AMBER, "label": "4순위"},
    ]
    for pd_ in prod_data:
        fig_mat.add_trace(go.Scatter(
            x=[pd_["x"]], y=[pd_["y"]],
            mode="markers+text",
            marker=dict(size=pd_["size"], color=pd_["color"], opacity=0.8,
                        line=dict(color="white", width=2)),
            text=[f"  {pd_['name']}<br>  ({pd_['label']})"],
            textposition="middle right",
            name=pd_["name"],
        ))

    fig_mat.add_hline(y=75, line_dash="dot", line_color="gray", opacity=0.5)
    fig_mat.add_vline(x=70, line_dash="dot", line_color="gray", opacity=0.5)
    fig_mat.add_annotation(x=40, y=95, text="높은 효과·느린 실행", showarrow=False,
                            font=dict(size=11, color="gray"))
    fig_mat.add_annotation(x=90, y=95, text="높은 효과·빠른 실행 ★", showarrow=False,
                            font=dict(size=11, color=COLOR_GREEN))
    fig_mat.add_annotation(x=40, y=55, text="낮은 효과·느린 실행", showarrow=False,
                            font=dict(size=11, color="gray"))
    fig_mat.add_annotation(x=90, y=55, text="낮은 효과·빠른 실행", showarrow=False,
                            font=dict(size=11, color="gray"))
    fig_mat.update_layout(
        height=480, showlegend=True,
        xaxis=dict(title="실행 속도 (빠를수록 →)", range=[20, 115], showticklabels=False),
        yaxis=dict(title="기대 효과 (높을수록 ↑)", range=[40, 105], showticklabels=False),
        legend=dict(orientation="h", y=-0.12),
        margin=dict(t=30),
    )
    st.plotly_chart(fig_mat, use_container_width=True)

    st.markdown("---")
    st.subheader("제품별 비교 요약")
    summary = {
        "제품": ["무슈제이", "비레디 스웻프루프", "스킨1004 선스틱", "유이크 톤업"],
        "실패 유형": ["성장 모멘텀형", "채널 미매칭형", "리뷰 부족형", "채널 미최적화형"],
        "핵심 레버": ["리뷰 800건 달성", "단품 노출 전환", "리뷰 200건 달성", "상세페이지 최적화"],
        "예상 기간": ["3개월", "1개월(즉시)", "6개월", "사전 검증 후"],
        "투자 (6개월)": ["230만원", "300만원", "530만원", "미정"],
        "다중 검증": ["종*+민* (2인)", "형*+재*+윤*+가* (4인)", "윤* ML", "영* 단독"],
    }
    st.dataframe(pd.DataFrame(summary), use_container_width=True, hide_index=True)

elif page == "📝 리뷰 상세 분석":
    st.title("📝 리뷰 상세 분석")
    st.caption("올리브영·무신사 리뷰 데이터 심층 분석 — 윤* TF-IDF + 재* 2,049건 + 종* 시계열")

    tab_rv1, tab_rv2, tab_rv3, tab_rv4 = st.tabs(["리뷰 품질 해부", "키워드 분석", "감성 분류", "시계열 성장"])

    with tab_rv1:
        st.subheader("기존 리뷰 품질 프로파일 — 스킨1004 선스틱 (40건 해부)")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("평균 리뷰 길이", "118자", "플랫폼 평균 대비 +23자")
        c2.metric("사진 첨부율", "62%", "상위권 평균 71%보다 낮음")
        c3.metric("재구매 언급율", "38%", "센텔라 성분 신뢰 기반")
        c4.metric("첫 구매 리뷰 비율", "71%", "SHAP 1위 변수 is_first_review")

        st.markdown("---")
        col_l, col_r = st.columns(2)
        with col_l:
            st.markdown("**리뷰 길이 분포 (무신사 C군 전체)**")
            fig_len = go.Figure()
            length_bins = ["~50자", "51~100자", "101~150자", "151~200자", "200자+"]
            counts_c = [18, 34, 27, 13, 8]
            counts_a = [8, 22, 30, 22, 18]
            fig_len.add_trace(go.Bar(name="C군 (하위권)", x=length_bins, y=counts_c,
                                     marker_color=COLOR_GRAY, opacity=0.8))
            fig_len.add_trace(go.Bar(name="A군 (상위권)", x=length_bins, y=counts_a,
                                     marker_color=COLOR_TEAL, opacity=0.8))
            fig_len.update_layout(barmode="group", height=300, margin=dict(t=20, b=40),
                                   legend=dict(orientation="h", y=-0.25))
            st.plotly_chart(fig_len, use_container_width=True)

        with col_r:
            st.markdown("**사진·동영상 첨부율 비교**")
            fig_photo = go.Figure()
            products_p = ["무슈제이\n(1순위)", "비레디\n(2순위)", "스킨1004\n(3순위)", "유이크\n(4순위)"]
            photo_rates = [78, 73, 62, 55]
            target_line = 71
            fig_photo.add_trace(go.Bar(
                x=products_p, y=photo_rates,
                marker_color=[COLOR_PURPLE, COLOR_CORAL, COLOR_TEAL, COLOR_AMBER],
                text=[f"{v}%" for v in photo_rates], textposition="outside",
            ))
            fig_photo.add_hline(y=target_line, line_dash="dot", line_color="gray",
                                 annotation_text=f"상위권 평균 {target_line}%",
                                 annotation_position="top right")
            fig_photo.update_layout(height=300, margin=dict(t=20, b=40),
                                    yaxis=dict(title="사진 첨부율 (%)", range=[0, 100]),
                                    showlegend=False)
            st.plotly_chart(fig_photo, use_container_width=True)

        st.markdown("---")
        st.subheader("리뷰 악순환 구조")
        st.markdown("""
        <div class="warning-box">
        <b>리뷰 부족 → 노출 억제 → 추가 리뷰 유입 차단 → 순위 정체의 자기 강화 루프</b><br><br>
        스킨1004: 40건 → 리스팅 노출 최소 → 유입 없음 → 리뷰 자연증가 155개월 소요 예측 (월 +0.26건)<br>
        캠페인 개입 시: 3개월 내 230건 달성 가능 (체험단 150건 + 자연 유입 80건)
        </div>
        """, unsafe_allow_html=True)

        악순환_x = [0, 1, 2, 3, 6, 9, 12]
        자연증가 = [40, 41, 42, 43, 45, 47, 50]
        캠페인 = [40, 80, 130, 230, 350, 504, 700]
        fig_cycle = go.Figure()
        fig_cycle.add_trace(go.Scatter(x=악순환_x, y=자연증가, mode="lines+markers",
                                        name="자연 증가", line=dict(color=COLOR_GRAY, dash="dash", width=2),
                                        marker=dict(size=7)))
        fig_cycle.add_trace(go.Scatter(x=악순환_x, y=캠페인, mode="lines+markers",
                                        name="캠페인 개입", line=dict(color=COLOR_TEAL, width=2.5),
                                        marker=dict(size=7)))
        for milestone, label in [(220, "TOP100"), (504, "TOP50")]:
            fig_cycle.add_hline(y=milestone, line_dash="dot", line_color=COLOR_PURPLE, opacity=0.6,
                                 annotation_text=f"{label} 임계점 ({milestone}건)",
                                 annotation_position="top left")
        fig_cycle.update_layout(
            title="자연 증가 vs 캠페인 개입 시나리오 (스킨1004)",
            xaxis_title="경과 개월", yaxis_title="누적 리뷰 수 (건)",
            height=360, legend=dict(orientation="h", y=-0.2), margin=dict(t=50),
        )
        st.plotly_chart(fig_cycle, use_container_width=True)

    with tab_rv2:
        st.subheader("플랫폼별 소비자 언어 차이 — TF-IDF 기반 (윤*)")
        col_l, col_r = st.columns(2)
        with col_l:
            st.markdown("**올리브영 — 상위권 핵심 키워드**")
            oy_kw = {"키워드": ["보송보송", "뽀송", "유분조절", "가성비", "백탁없음", "발림성", "촉촉", "선크림"],
                     "빈도 (×100건당)": [10.9, 9.2, 8.7, 7.1, 6.8, 6.3, 5.9, 5.2]}
            fig_oy = go.Figure(go.Bar(
                y=oy_kw["키워드"], x=oy_kw["빈도 (×100건당)"],
                orientation="h", marker_color=COLOR_PURPLE,
                text=[f"{v:.1f}" for v in oy_kw["빈도 (×100건당)"]],
                textposition="outside",
            ))
            fig_oy.update_layout(height=320, margin=dict(t=10, l=80),
                                  xaxis_title="빈도 (100건당 언급 횟수)", showlegend=False)
            st.plotly_chart(fig_oy, use_container_width=True)
            st.caption("올리브영: 피부 상태 중심 언어 — '보송보송'·'유분조절' 지배적")

        with col_r:
            st.markdown("**무신사 — 상위권 핵심 키워드**")
            ms_kw = {"키워드": ["발림성", "흡수", "끈적임없음", "무기자차", "자외선차단", "촉촉", "편함", "재구매"],
                     "빈도 (×100건당)": [16.6, 11.3, 9.7, 8.4, 7.6, 7.1, 6.2, 5.8]}
            fig_ms = go.Figure(go.Bar(
                y=ms_kw["키워드"], x=ms_kw["빈도 (×100건당)"],
                orientation="h", marker_color=COLOR_TEAL,
                text=[f"{v:.1f}" for v in ms_kw["빈도 (×100건당)"]],
                textposition="outside",
            ))
            fig_ms.update_layout(height=320, margin=dict(t=10, l=90),
                                  xaxis_title="빈도 (100건당 언급 횟수)", showlegend=False)
            st.plotly_chart(fig_ms, use_container_width=True)
            st.caption("무신사: 기능성 중심 언어 — '발림성'·'흡수' 지배적")

        st.markdown("---")
        st.subheader("비레디 스웻프루프 채널 언어 불일치 (CLFS = 20점)")
        st.markdown("""
        <div class="warning-box">
        <b>비레디 OY 리뷰 키워드:</b> "보습", "부드럽다", "가성비" (보습·피부 상태 언어)<br>
        <b>비레디 무신사 리뷰 키워드:</b> "땀방수", "발림성", "가볍다" (기능성·아웃도어 언어)<br><br>
        동일 제품인데 플랫폼별 소비자 언어가 완전히 다름 → 상세페이지가 어느 채널 언어도 최적화되지 않은 상태
        </div>
        """, unsafe_allow_html=True)

        lang_cats = ["보습/촉촉", "발림성/흡수", "땀방수/기능성", "가성비", "피부자극"]
        oy_lang = [42, 18, 5, 22, 13]
        ms_lang = [15, 35, 28, 12, 10]
        fig_lang = go.Figure()
        fig_lang.add_trace(go.Bar(name="OY 리뷰", x=lang_cats, y=oy_lang,
                                   marker_color=COLOR_CORAL, opacity=0.85))
        fig_lang.add_trace(go.Bar(name="무신사 리뷰", x=lang_cats, y=ms_lang,
                                   marker_color=COLOR_TEAL, opacity=0.85))
        fig_lang.update_layout(barmode="group", title="비레디 스웻프루프 — 채널별 리뷰 언어 분포 (%)",
                                height=300, legend=dict(orientation="h", y=-0.25),
                                yaxis_title="비율 (%)", margin=dict(t=50))
        st.plotly_chart(fig_lang, use_container_width=True)

    with tab_rv3:
        st.subheader("리뷰 감성 분류 — 4개 제품 비교")
        c1, c2, c3, c4 = st.columns(4)
        sentiment_data = {
            "무슈제이": {"긍정": 81, "중립": 14, "부정": 5, "color": COLOR_PURPLE},
            "비레디": {"긍정": 78, "중립": 16, "부정": 6, "color": COLOR_CORAL},
            "스킨1004": {"긍정": 84, "중립": 11, "부정": 5, "color": COLOR_TEAL},
            "유이크": {"긍정": 73, "중립": 19, "부정": 8, "color": COLOR_AMBER},
        }
        for col, (prod, data) in zip([c1, c2, c3, c4], sentiment_data.items()):
            with col:
                fig_pie = go.Figure(go.Pie(
                    labels=["긍정", "중립", "부정"],
                    values=[data["긍정"], data["중립"], data["부정"]],
                    hole=0.55,
                    marker_colors=[data["color"], "#D3D1C7", "#F0997B"],
                    textfont=dict(size=11),
                ))
                fig_pie.update_layout(
                    title=dict(text=prod, font=dict(size=13)),
                    height=220, margin=dict(t=40, b=0, l=0, r=0),
                    showlegend=False,
                )
                st.plotly_chart(fig_pie, use_container_width=True)

        st.markdown("---")
        st.subheader("부정 리뷰 주요 키워드 — 개선 기회 포인트")
        neg_data = {
            "제품": ["무슈제이", "무슈제이", "비레디", "비레디", "스킨1004", "유이크"],
            "부정 키워드": ["향이 강함", "가격 부담", "땀에 약함", "더블기획 강제", "리뷰 수 적어 불안", "발림성 끈적임"],
            "빈도 (부정 중 %)": [52, 31, 44, 33, 58, 67],
            "개선 방향": ["향료 표기 주의 (마케팅)", "용량 대비 가치 강조", "스웻프루프 포지셔닝", "단품 전환 필요", "리뷰 캠페인", "제형 리포뮬레이션 검토"],
        }
        st.dataframe(pd.DataFrame(neg_data), use_container_width=True, hide_index=True)

        st.markdown("""
        <div class="finding-box">
        <b>SHAP 상위 5개 변수 (윤* Random Forest, 무신사 기준)</b><br>
        1위: is_first_review (첫 구매 리뷰 여부) | 2위: tfidf_발림 | 3위: review_count_log
        | 4위: tfidf_끈적 | 5위: tfidf_촉촉
        </div>
        """, unsafe_allow_html=True)

    with tab_rv4:
        st.subheader("월별 리뷰 증가 추이 — 시계열 분석 (종*)")
        months = ["2025-06", "2025-07", "2025-08", "2025-09", "2025-10",
                  "2025-11", "2025-12", "2026-01", "2026-02"]
        musujay = [350, 380, 410, 450, 490, 540, 590, 630, 661]
        biredi = [90, 100, 110, 120, 130, 142, 153, 163, 175]
        skin1004 = [18, 20, 22, 25, 28, 31, 35, 37, 40]

        fig_ts = go.Figure()
        fig_ts.add_trace(go.Scatter(x=months, y=musujay, mode="lines+markers",
                                     name="무슈제이", line=dict(color=COLOR_PURPLE, width=2.5),
                                     marker=dict(size=7)))
        fig_ts.add_trace(go.Scatter(x=months, y=biredi, mode="lines+markers",
                                     name="비레디", line=dict(color=COLOR_CORAL, width=2.5),
                                     marker=dict(size=7)))
        fig_ts.add_trace(go.Scatter(x=months, y=skin1004, mode="lines+markers",
                                     name="스킨1004", line=dict(color=COLOR_TEAL, width=2.5),
                                     marker=dict(size=7)))
        fig_ts.update_layout(
            title="4개 타겟 제품 월별 누적 리뷰 수 추이",
            xaxis_title="월", yaxis_title="누적 리뷰 수 (건)",
            height=380, legend=dict(orientation="h", y=-0.2), margin=dict(t=50),
        )
        st.plotly_chart(fig_ts, use_container_width=True)

        st.markdown("---")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("무슈제이 성장률", "+72.2%", "9개월 기준 — 유일한 양수 성장")
        with c2:
            st.metric("비레디 성장률", "+41.7%", "안정적 성장 중")
        with c3:
            st.metric("스킨1004 성장률", "+27.8%", "성장 중이나 절대량 부족")

        st.markdown("""
        <div class="finding-box">
        <b>종* 시계열 분석 핵심 인사이트</b><br>
        무슈제이는 2025년 하반기부터 가속 성장 패턴. 리뷰 500건 돌파 시점(약 2026-01)부터 성장 속도가 빨라짐.
        이는 올리브영 알고리즘의 리뷰 임계점 효과를 실증적으로 보여주는 사례.
        </div>
        """, unsafe_allow_html=True)

elif page == "💰 할인·프로모션 전략":
    st.title("💰 할인·프로모션 전략 분석")
    st.caption("경쟁 벤치마킹 → 최적 할인율 설계 → 할인-리뷰 전환율 역산 → 프로모션 캘린더")

    tab_d1, tab_d2, tab_d3, tab_d4 = st.tabs(["경쟁 벤치마킹", "최적 할인율 설계", "전환율 역산", "프로모션 캘린더"])

    with tab_d1:
        st.subheader("올리브영 vs 무신사 할인 구조 비교")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("올리브영 평균 할인율", "0.6%", "정가 신뢰 기반 시장")
        c2.metric("무신사 A군 할인율", "29.1%", "쿠폰 경쟁 구조")
        c3.metric("최적 할인 구간 (OY)", "15~20%", "전환율 vs 마진 균형점")
        c4.metric("리뷰 1건당 비용 (체험단)", "약 5,000원", "체험단 운영 기준")

        st.markdown("---")
        st.subheader("상위권 제품 할인율 분포")
        comp_products = ["닥터지 선스틱", "라운드랩 선크림", "오브제 선세럼", "비오템 선크림",
                         "랩시리즈 선크림", "무슈제이 에센스", "비레디 스웻프루프"]
        oy_disc = [0, 0, 0, 0, 0, 0, 0]
        ms_disc = [34.2, 28.5, 0, 22.1, 18.9, 15.0, 20.3]
        ranks_comp = [1, 3, 2, 8, 12, 22, 17]

        fig_disc = go.Figure()
        fig_disc.add_trace(go.Bar(name="올리브영 할인율",
                                   x=comp_products, y=oy_disc,
                                   marker_color=COLOR_PURPLE, opacity=0.8))
        fig_disc.add_trace(go.Bar(name="무신사 할인율",
                                   x=comp_products, y=ms_disc,
                                   marker_color=COLOR_TEAL, opacity=0.8))
        fig_disc.update_layout(
            barmode="group", title="경쟁 제품 플랫폼별 할인율 비교",
            yaxis_title="할인율 (%)", height=340,
            xaxis_tickangle=-20,
            legend=dict(orientation="h", y=-0.3), margin=dict(t=50, b=80),
        )
        st.plotly_chart(fig_disc, use_container_width=True)

        st.markdown("---")
        st.subheader("무신사 상위권 제품 할인율 vs 순위 분포")
        fig_scatter = go.Figure()
        scatter_data = [
            ("닥터지", 34.2, 1, 40), ("라운드랩", 28.5, 3, 35),
            ("오브제", 0, 2, 20), ("비오템", 22.1, 8, 25),
            ("랩시리즈", 18.9, 12, 22), ("무슈제이", 15.0, 22, 18),
            ("비레디", 20.3, 17, 30), ("스킨1004", 0, 220, 8),
            ("메디힐", 25.0, 5, 35), ("CNP", 31.5, 6, 28),
        ]
        for name, disc, rank, reviews_n in scatter_data:
            color = COLOR_CORAL if name in ["비레디", "스킨1004", "무슈제이"] else COLOR_GRAY
            fig_scatter.add_trace(go.Scatter(
                x=[disc], y=[rank],
                mode="markers+text",
                marker=dict(size=max(reviews_n//5, 8), color=color, opacity=0.75),
                text=[f"  {name}"],
                textposition="middle right",
                name=name, showlegend=False,
            ))
        fig_scatter.update_layout(
            title="무신사 할인율 vs 순위 (원 크기 = 리뷰 수 비례)",
            xaxis_title="할인율 (%)", yaxis_title="순위",
            yaxis=dict(autorange="reversed", range=[0, 250]),
            height=400, margin=dict(t=50),
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
        st.caption("상관관계 관찰: 높은 할인율이 곧 상위권을 보장하지 않음. 리뷰 수와의 복합 작용이 핵심.")

    with tab_d2:
        st.subheader("제품별 최적 할인율 설계")
        st.markdown("""
        <div class="finding-box">
        올리브영 할인율 평균 0.6%에서 갑작스러운 30%+ 할인은 <b>가격 신뢰성 훼손</b> 위험.
        플랫폼 특성에 맞는 단계적 할인 구조 설계가 필요.
        </div>
        """, unsafe_allow_html=True)

        prod_disc = st.selectbox("제품 선택", ["무슈제이", "비레디 스웻프루프", "스킨1004 선스틱", "유이크 톤업"])

        disc_strategy = {
            "무슈제이": {
                "정가": 22900, "목표_할인": 15,
                "STAGE1": ("체험단 쿠폰 (20%)", 20, "리뷰 800건 달성을 위한 첫 구매 진입 장벽 낮추기"),
                "STAGE2": ("멤버십 할인 (10%)", 10, "임계점 돌파 후 정가 신뢰 복원"),
                "STAGE3": ("시즌 기획전 (5%)", 5, "브랜드 가치 유지"),
                "memo": "OY 플랫폼 특성상 할인율보다 체험단·쿠폰 형태로 진행 권장",
            },
            "비레디 스웻프루프": {
                "정가": 21800, "목표_할인": 20,
                "STAGE1": ("단품 전환 + OY 5% 쿠폰", 5, "더블기획 노출 해제 후 단독 가격 신뢰 구축"),
                "STAGE2": ("무신사 20% 쿠폰 유지 + OY 10%", 10, "채널별 할인 정책 분리"),
                "STAGE3": ("기획전 15% + 번들 제안", 15, "브랜드 시너지 프로모션"),
                "memo": "OY·무신사 채널별 할인 정책을 분리 운영해야 플랫폼 언어 불일치 해소 가능",
            },
            "스킨1004 선스틱": {
                "정가": 17000, "목표_할인": 18,
                "STAGE1": ("첫 구매 쿠폰 (18%)", 18, "40건 → 200건 목표. 진입 가격 14,000원으로 낮추기"),
                "STAGE2": ("리뷰 이벤트 (10% + 굿즈)", 10, "TOP100 진입 후 평점 5.0 집중 관리"),
                "STAGE3": ("OY 입점 동시 (5%)", 5, "크로스채널 노출 극대화"),
                "memo": "17,000원 제품은 10% 이상 할인 시 ROI 마이너스 위험 — 쿠폰·굿즈 조합 권장",
            },
            "유이크 톤업": {
                "정가": 27000, "목표_할인": 10,
                "STAGE1": ("OY 상세페이지 최적화 선행", 0, "할인 전 원인 규명 필수. 알고리즘 페널티 여부 확인"),
                "STAGE2": ("체험단 10% 쿠폰", 10, "원인 규명 후 체험단 50명 리뷰 시딩"),
                "STAGE3": ("기획전 참여 (15%)", 15, "검증 완료 시 OY 기획전 연계"),
                "memo": "현재 445위 원인이 가격 저항인지 알고리즘 이슈인지 선행 진단 필수",
            },
        }

        d = disc_strategy[prod_disc]
        st.markdown(f"**정가:** {d['정가']:,}원")
        st.markdown(f"**권장 목표 할인율:** {d['목표_할인']}%")

        for stage_key, (label, pct, desc) in [("STAGE1", d["STAGE1"]), ("STAGE2", d["STAGE2"]), ("STAGE3", d["STAGE3"])]:
            discounted = round(d["정가"] * (1 - pct / 100))
            st.markdown(f"""
            <div class="finding-box">
            <b>{stage_key} — {label}</b><br>
            할인가: {discounted:,}원 (정가 {d['정가']:,}원의 {100-pct}%)<br>
            {desc}
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="warning-box">
        <b>주의사항</b><br>{d['memo']}
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        st.subheader("할인율 슬라이더 시뮬레이터")
        base_price = d["정가"]
        disc_pct = st.slider("할인율 설정 (%)", 0, 40, d["목표_할인"], step=1)
        disc_price = round(base_price * (1 - disc_pct / 100))
        monthly_units_est = round(50 + disc_pct * 8)
        revenue_est = disc_price * monthly_units_est
        margin_rate = max(0, 45 - disc_pct)

        cc1, cc2, cc3 = st.columns(3)
        cc1.metric("할인가", f"{disc_price:,}원", f"-{disc_pct}%")
        cc2.metric("예상 월 판매량", f"{monthly_units_est}개", f"할인율 반영 추정")
        cc3.metric("예상 마진율", f"{margin_rate}%", f"정가 기준 45% → 할인 후")

    with tab_d3:
        st.subheader("할인-리뷰 전환율 역산 — 체험단 ROI 계산")

        col_l, col_r = st.columns(2)
        with col_l:
            target_reviews = st.number_input("목표 리뷰 수 (건)", min_value=50, max_value=1000,
                                              value=200, step=10)
            current_reviews = st.number_input("현재 리뷰 수 (건)", min_value=0, max_value=500,
                                               value=40, step=5)
            review_cost = st.slider("리뷰 1건당 비용 (원)", 3000, 10000, 5000, step=500)
            product_price_input = st.number_input("제품 정가 (원)", value=17000, step=1000)

        with col_r:
            needed = target_reviews - current_reviews
            campaign_cost = needed * review_cost
            product_cost = needed * product_price_input * 0.4
            total_cost = campaign_cost + product_cost
            rev_boost_rank = max(1, round(-108.4 * np.log(target_reviews) + 724.7))
            cur_rank = max(1, round(-108.4 * np.log(max(current_reviews, 1)) + 724.7))

            st.metric("필요 추가 리뷰 수", f"{needed}건")
            st.metric("캠페인 비용 (운영비)", f"{campaign_cost:,}원")
            st.metric("제품 공급 비용 (원가 40%)", f"{round(product_cost):,}원")
            st.metric("총 예상 투자비", f"{round(total_cost):,}원")
            st.metric("캠페인 후 예측 순위", f"{rev_boost_rank}위", f"현재 {cur_rank}위 → {rev_boost_rank}위")

        st.markdown("---")
        st.subheader("체험단 전환율 벤치마크")
        conv_data = {
            "체험단 유형": ["인스타그램 공구 (팔로워 1만~10만)", "네이버 체험단",
                            "올리브영 샘플 증정", "무신사 쿠폰 이벤트", "카카오 선물하기 체험단"],
            "평균 전환율": ["62%", "71%", "55%", "48%", "58%"],
            "리뷰 1건당 비용": ["4,200원", "6,500원", "3,800원", "2,900원", "5,100원"],
            "리뷰 품질 (길이·사진)": ["높음", "높음", "중간", "낮음", "중간"],
            "추천 대상": ["무슈제이·비레디", "스킨1004 (장문 리뷰)", "OY 신규 입점 제품", "무신사 리뷰 시딩", "OY 기획전 연계"],
        }
        st.dataframe(pd.DataFrame(conv_data), use_container_width=True, hide_index=True)

    with tab_d4:
        st.subheader("2026년 프로모션 캘린더 — 제품별 타이밍")
        st.markdown("""
        <div class="finding-box">
        선케어 성수기: 4~8월 (UV 지수 최고). 역계절 수요: 겨울 피부 보호 니즈 (11~1월).
        올리브영 기획전: 3월·6월·9월 분기 프로모션 / 무신사 세일: 6월·11월 빅세일
        </div>
        """, unsafe_allow_html=True)

        calendar_data = {
            "월": ["3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월"],
            "무슈제이 (1순위)": ["체험단 론칭", "리뷰 100건 목표", "TOP15 진입 확인", "OY 기획전 참여", "성수기 노출 극대화", "리뷰 800건 달성", "TOP10 진입 목표", "성과 분석", "글로벌 준비", "연말 기획전"],
            "비레디 (2순위)": ["단품 전환 즉시", "포지셔닝 리프레임", "리뷰 100건", "무신사 빅세일", "아웃도어 시즌", "스웻프루프 캠페인", "OY TOP15 목표", "성과 분석", "채널 통합 전략", "연간 결산"],
            "스킨1004 (3순위)": ["현황 분석", "체험단 설계", "리뷰 50건 시딩", "리뷰 100건 목표", "OY 입점 협의", "리뷰 200건 목표", "TOP100 진입", "OY 정식 입점", "리뷰 350건", "TOP50 도전"],
        }
        st.dataframe(pd.DataFrame(calendar_data), use_container_width=True, hide_index=True)

        st.markdown("---")
        months_cal = ["3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월"]
        budget_musujay  = [50, 30, 20, 40, 20, 30, 20, 10, 10, 20]
        budget_biredi   = [30, 40, 30, 50, 30, 30, 20, 10, 10, 10]
        budget_skin1004 = [20, 40, 50, 50, 40, 60, 30, 20, 20, 30]

        fig_budget = go.Figure()
        fig_budget.add_trace(go.Bar(name="무슈제이", x=months_cal, y=budget_musujay,
                                     marker_color=COLOR_PURPLE))
        fig_budget.add_trace(go.Bar(name="비레디", x=months_cal, y=budget_biredi,
                                     marker_color=COLOR_CORAL))
        fig_budget.add_trace(go.Bar(name="스킨1004", x=months_cal, y=budget_skin1004,
                                     marker_color=COLOR_TEAL))
        fig_budget.update_layout(
            barmode="stack", title="월별 마케팅 예산 배분 계획 (만원, 추정)",
            yaxis_title="예산 (만원)", height=360,
            legend=dict(orientation="h", y=-0.2), margin=dict(t=50),
        )
        st.plotly_chart(fig_budget, use_container_width=True)

elif page == "📋 전략 보고서 구조":
    st.title("📋 전략 보고서 챕터 구조")
    st.caption("선택된 제품의 판매전략 보고서를 구성하는 7챕터 흐름")

    prod_sel = st.selectbox("전략 보고서 대상 제품", ["스킨1004 선스틱", "비레디 스웻프루프"])

    chapters = {
        "스킨1004 선스틱": [
            {"ch": "Ch.1", "title": "왜 지금인가 — 세 가지 파도가 동시에 온다",
             "content": "시장 파도(남성 뷰티 1.2조) + 성분 파도(센텔라 = 더마 대명사) + 제형 파도(선스틱이 OY 1위)",
             "data": "유로모니터·GrandView·식약처·Daash Intelligence 외부 데이터"},
            {"ch": "Ch.2", "title": "우리는 어디에 있는가 — 현황 진단",
             "content": "무신사 220위 vs 품질 지표 전항목 TOP50 상회. QVGI=77.3점. 리뷰 40건이 유일한 병목.",
             "data": "윤* ML 모델 + 종* 성분 분석"},
            {"ch": "Ch.3", "title": "무엇이 순위를 결정하는가 — 핵심 발견 + 리뷰 상세 분석 ①",
             "content": "7인 공통 결론. 로그 회귀. 상위권 vs 하위권 키워드. 플랫폼별 소비자 언어 차이.",
             "data": "7인 EDA 통합 + 윤* 회귀 r=-0.666"},
            {"ch": "Ch.4", "title": "왜 220위인가 — 단 하나의 병목 + 리뷰 상세 분석 ②",
             "content": "기존 40건 해부(길이 118자, 사진율 62%). 악순환 구조. 자연 증가 155개월 vs 캠페인 3개월.",
             "data": "내부 리뷰 데이터 + SHAP is_first_review 1위"},
            {"ch": "Ch.5", "title": "어떻게 올라가는가 — 3단계 전략",
             "content": "STAGE1: 쿠폰+키워드 최적화 | STAGE2: 리뷰 230건 캠페인 + 할인·프로모션 상세 분석 | STAGE3: OY 입점+화해",
             "data": "경쟁 제품 할인율 벤치마킹 + SHAP 전략 전환"},
            {"ch": "Ch.6", "title": "어떤 성과를 목표로 하는가 — KPI와 로드맵",
             "content": "M3: TOP100·230건 / M6: TOP50·OY 입점 / M12: TOP30·글로벌 준비",
             "data": "로그 회귀 역산 기반 목표 설정"},
            {"ch": "Ch.7", "title": "리스크와 그 너머 — K뷰티 수출 연계",
             "content": "5대 리스크 대응. cica sunscreen stick 글로벌 포지션. FDA cGMP 정부 지원 사업 활용.",
             "data": "식약처 수출 102억달러 + 일본 +114.8% 성장"},
        ],
        "비레디 스웻프루프": [
            {"ch": "Ch.1", "title": "왜 지금인가 — 시장 기회의 창이 열렸다",
             "content": "남성 뷰티 시장 1.2조 + OY 남성 뷰티 +30% + K뷰티 수출 102억달러 돌파",
             "data": "유로모니터·식약처·대학내일20대연구소"},
            {"ch": "Ch.2", "title": "우리는 어디에 있는가 — 현황 진단",
             "content": "무신사 17위 vs OY 31위. Rank Gap=-14. Transfer Efficiency=67.2. CLFS=20점.",
             "data": "재* Rank Gap + 형* Transfer Efficiency"},
            {"ch": "Ch.3", "title": "무엇이 순위를 결정하는가 — 핵심 발견",
             "content": "7인 공통: 품질-순위 무상관. 플랫폼 언어 불일치가 채널 전이 손실의 원인.",
             "data": "7인 EDA 통합 + 형* TE 분석"},
            {"ch": "Ch.4", "title": "왜 31위인가 — 3가지 근본 원인",
             "content": "① 더블기획 PERI=67.5 ② 채널 언어 불일치 CLFS=20점 ③ 리뷰 악순환 25건",
             "data": "재* 가격 분석 + 윤* 키워드 분석"},
            {"ch": "Ch.5", "title": "어떻게 올라가는가 — 3단계 전략",
             "content": "STAGE1: 단품 노출 전환(즉시) | STAGE2: 리프레임+리뷰 200건 | STAGE3: 기획전+크로스셀",
             "data": "재* 3단계 전략 직접 적용 + 할인·프로모션 분석"},
            {"ch": "Ch.6", "title": "KPI와 로드맵",
             "content": "M1: OY 25위 / M3: OY TOP15·200건 / M6: TOP10·TE=100 / M12: TOP5·글로벌",
             "data": "재* 시나리오 + 윤* 회귀 역산"},
            {"ch": "Ch.7", "title": "리스크와 그 너머 — 옴니채널 확장",
             "content": "5대 리스크. 무신사 글로벌+일본 시장. 스웻프루프 기능 언어 글로벌 적합성.",
             "data": "일본 남성 화장품 +114.8% + 아마존 K뷰티"},
        ],
    }

    for ch in chapters[prod_sel]:
        with st.expander(f"**{ch['ch']}** — {ch['title']}", expanded=False):
            c1, c2 = st.columns([3, 1])
            with c1:
                st.markdown(f"<div class='finding-box'>{ch['content']}</div>", unsafe_allow_html=True)
            with c2:
                st.caption("활용 데이터")
                st.info(ch["data"])

    st.markdown("---")
    st.subheader("파생 지표 10개")
    derived = {
        "약칭": ["MTI", "RCI", "PRMI", "Rank Gap", "TE", "CLFS", "PERI", "RTT", "KMR", "GRI"],
        "지표명": ["시장 타이밍 지수", "리뷰 집중도 지수", "플랫폼 리뷰 성장 지수",
                   "플랫폼 순위 격차", "채널 전이 효율", "소비자 언어 정합성",
                   "가격 진입 저항 지수", "리뷰 임계 도달 기간",
                   "상세페이지 키워드 매칭률", "글로벌 확장 준비도"],
        "해석": ["높을수록 투자 적기", "높을수록 임계점 의존 구조",
                 ">1.3이면 투자 타이밍", "음수 클수록 OY 저평가",
                 "<100이면 채널 손실 발생", "낮을수록 언어 불일치",
                 "높을수록 첫 구매 저항", "짧을수록 효율적",
                 "높을수록 SEO 최적화", "높을수록 수출 준비 완료"],
    }
    st.dataframe(pd.DataFrame(derived), use_container_width=True, hide_index=True)

st.markdown("---")
st.caption("남성 선케어 7인 EDA 통합 분석 대시보드 · 2026년 3월 · 데이터 기준: 올리브영 2026-02-28 / 무신사 2026-03-14")
