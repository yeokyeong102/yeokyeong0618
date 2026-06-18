import streamlit as st
import math

st.set_page_config(page_title="분수 학습 앱", page_icon="🍕", layout="centered")

st.title("🍕 분수 학습 앱")
st.write("피자를 나누어 분수를 배워요!")
st.write("---")

# 사이드바에서 입력받기
st.sidebar.header("⚙️ 설정")
portions = st.sidebar.slider(
    "피자를 몇 등분할까요?",
    min_value=2,
    max_value=12,
    value=4,
    step=1
)

selected_portions = st.sidebar.slider(
    "그 중 몇 조각을 먹을까요?",
    min_value=1,
    max_value=portions,
    value=1,
    step=1
)

# 메인 영역에 설명 표시
col1, col2 = st.columns(2)

with col1:
    st.subheader("🎨 피자 그림")
    
    # 분리 보기 옵션
    split_view = st.sidebar.checkbox("조각을 분리해서 보기")
    split_distance = st.sidebar.slider("분리 거리", min_value=0, max_value=30, value=8)

    # SVG로 피자 그리기 (조각별로 그룹을 만들어 이동시킴)
    slice_paths = []
    toppings_per_slice = []

    radius = 80
    cx, cy = 100, 100

    for i in range(portions):
        start_angle = 2 * math.pi * i / portions - math.pi / 2
        end_angle = 2 * math.pi * (i + 1) / portions - math.pi / 2
        x1 = cx + radius * math.cos(start_angle)
        y1 = cy + radius * math.sin(start_angle)
        x2 = cx + radius * math.cos(end_angle)
        y2 = cy + radius * math.sin(end_angle)

        # 중간 각도로 분리 이동 벡터 계산
        mid_angle = (start_angle + end_angle) / 2
        dx = math.cos(mid_angle) * (split_distance if split_view else 0)
        dy = math.sin(mid_angle) * (split_distance if split_view else 0)

        # 큰 호(large-arc-flag)는 각이 180도 이상일 때 1
        large_arc = 1 if (end_angle - start_angle) > math.pi else 0

        # 선택된 조각이면 색을 강조
        fill = "#FF6347" if i < selected_portions else "#FFD700"
        stroke = "#FF4500" if i < selected_portions else "#FF8C00"

        path = f'''<g transform="translate({dx:.2f},{dy:.2f})">
            <path d="M {cx} {cy} L {x1:.2f} {y1:.2f} A {radius} {radius} 0 {large_arc} 1 {x2:.2f} {y2:.2f} Z" fill="{fill}" opacity="0.95" stroke="{stroke}" stroke-width="1" />
        '''

        # 간단한 올리브 토핑을 각 조각에 추가 (조각과 같이 이동)
        # 토핑 좌표는 중심에서 약간 떨어진 위치에 고정
        topping_x = cx + (radius * 0.4) * math.cos(mid_angle)
        topping_y = cy + (radius * 0.4) * math.sin(mid_angle)
        path += f'<circle cx="{topping_x:.2f}" cy="{topping_y:.2f}" r="4" fill="#6B3E26" />'
        path += "</g>"

        slice_paths.append(path)

    svg_code = f"""
    <svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
        <!-- 배경 원: 전체 피자 윤곽 (투명하게) -->
        <circle cx="{cx}" cy="{cy}" r="{radius}" fill="#FDE68A" opacity="0.25" />
        {''.join(slice_paths)}
    </svg>
    """

    st.markdown(svg_code, unsafe_allow_html=True)

with col2:
    st.subheader("📊 분수 정보")
    st.metric("전체 조각 수", portions)
    st.metric("선택된 조각", selected_portions)
    
    # 분수 표시
    st.markdown(f"### 분수로 나타내면")
    st.markdown(f"<h1 style='text-align: center; color: #FF6347;'>{selected_portions}/{portions}</h1>", unsafe_allow_html=True)
    
    # 백분율로도 표시
    percentage = (selected_portions / portions) * 100
    st.markdown(f"### 백분율로는")
    st.markdown(f"<h2 style='text-align: center; color: #FF8C00;'>{percentage:.1f}%</h2>", unsafe_allow_html=True)

st.write("---")
st.write("💡 **팁**: 슬라이더를 움직여서 다양한 분수를 만들어보세요!")
