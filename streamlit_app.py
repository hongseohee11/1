import streamlit as st
import pandas as pd

if 'page' not in st.session_state:
    st.session_state['page'] = 'main'

def go_graph(edited_df, chosen):
    st.session_state['edited_table'] = edited_df.to_dict()
    st.session_state['chosen_topic'] = chosen
    st.session_state['page'] = 'graph'
    st.experimental_rerun()

def go_main():
    st.session_state['page'] = 'main'
    st.experimental_rerun()


def render_main():
    st.set_page_config(page_title="주제 선택 블랭크", layout="centered")
    st.title("다음 중 하나의 주제를 선택하세요")
    st.write("아래 항목 중 하나를 선택하세요. '기타'는 직접 입력할 수 있습니다.")

    topics = [
        "일주일간 기온변화",
        "최근 5년간 키 변화",
        "일주일 간 소비 변화",
        "좋아하는 가수의 일주일간 차트 순위 변화",
        "기타",
    ]

    st.subheader("주제 선택")
    selected = st.radio("주제 목록", topics, index=0)
    if selected == "기타":
        custom = st.text_input("직접 입력하세요", key="custom_topic", placeholder="여기에 자신만의 주제를 입력하세요")
        chosen = custom.strip() if custom and custom.strip() else "(미입력)"
    else:
        chosen = selected

    st.write("---")

    # 7열 × 2행 표
    st.subheader("주제 관련 표 (7열 × 2행)")
    cols = [f"열{i}" for i in range(1, 8)]
    data = [["" for _ in range(7)] for _ in range(2)]
    df = pd.DataFrame(data, columns=cols)

    if chosen and chosen != "(미입력)":
        st.caption(f"선택된 주제: {chosen} — 아래 표를 학습자가 직접 편집할 수 있습니다.")
    else:
        st.caption("(주제가 정해지면 표에 주제명을 반영해 설명을 추가할 수 있습니다)")

    try:
        edited = st.data_editor(df, use_container_width=True)
    except Exception:
        edited = st.experimental_data_editor(df, use_container_width=True)

    st.write("(표는 7열×2행이며 직접 편집할 수 있습니다.)")

    # 그래프 페이지로 이동하는 버튼 (맨 밑)
    if st.button("그래프 그리러가기"):
        go_graph(edited, chosen)


def render_graph():
    st.set_page_config(page_title="그래프", layout="centered")
    st.header("그래프 페이지")
    chosen = st.session_state.get('chosen_topic', '(미입력)')
    st.write(f"선택된 주제: {chosen}")

    table_dict = st.session_state.get('edited_table')
    if table_dict:
        df = pd.DataFrame(table_dict)
        st.write("편집된 표:")
        st.dataframe(df)
        # 간단한 시도: 숫자형 열이 있으면 라인차트 표시
        try:
            numeric = df.apply(pd.to_numeric, errors='coerce')
            if numeric.select_dtypes('number').shape[1] > 0:
                st.line_chart(numeric.dropna(axis=1, how='all'))
            else:
                st.info("표에 숫자형 데이터가 없어서 기본 차트를 표시할 수 없습니다.")
        except Exception:
            st.info("차트 생성 중 오류가 발생했습니다.")
    else:
        st.info("편집된 표가 없습니다. 메인 페이지로 돌아가 표를 작성해 주세요.")

    if st.button("돌아가기"):
        go_main()


if st.session_state.get('page') == 'main':
    render_main()
else:
    render_graph()
import streamlit as st
import pandas as pd

st.set_page_config(page_title="주제 선택 블랭크", layout="centered")
st.title("다음 중 하나의 주제를 선택하세요")
st.write("아래 항목 중 하나를 선택하세요. '기타'는 직접 입력할 수 있습니다.")

topics = [
    "일주일간 기온변화",
    "최근 5년간 키 변화",
    "일주일 간 소비 변화",
    "좋아하는 가수의 일주일간 차트 순위 변화",
    "기타",
]

# 단일 선택(라디오)으로 주제 선택
st.subheader("주제 선택")
selected = st.radio("주제 목록", topics, index=0)
if selected == "기타":
    custom = st.text_input("직접 입력하세요", key="custom_topic", placeholder="여기에 자신만의 주제를 입력하세요")
    chosen = custom.strip() if custom and custom.strip() else "(미입력)"
else:
    chosen = selected

st.write("---")
st.success(f"선택된 주제: {chosen}")

# 주제 선정칸 바로 아래에 7열 × 2행의 편집 가능한 표를 표시
st.subheader("주제 관련 표 (7열 × 2행)")
cols = [f"열{i}" for i in range(1, 8)]
data = [["" for _ in range(7)] for _ in range(2)]
df = pd.DataFrame(data, columns=cols)

if chosen and chosen != "(미입력)":
    st.caption(f"선택된 주제: {chosen} — 아래 표를 학습자가 직접 편집할 수 있습니다.")
else:
    st.caption("(주제가 정해지면 표에 주제명을 반영해 설명을 추가할 수 있습니다)")

try:
    edited = st.data_editor(df, use_container_width=True)
except Exception:
    edited = st.experimental_data_editor(df, use_container_width=True)

st.write("(표는 7열×2행이며 직접 편집할 수 있습니다.)")

st.write("원하시면 편집된 표를 CSV로 저장하는 기능을 추가해 드릴게요.")
import streamlit as st
import pandas as pd

st.set_page_config(page_title="주제 선택 블랭크", layout="centered")
st.title("다음 중 하나의 주제를 선택하세요")
st.write("아래 항목 중 하나를 선택하세요. '기타'는 직접 입력할 수 있습니다.")

topics = [
    "일주일간 기온변화",
    "최근 5년간 키 변화",
    "일주일 간 소비 변화",
    "좋아하는 가수의 일주일간 차트 순위 변화",
    "기타",
]

# 단일 선택(라디오)으로 주제 선택
st.subheader("주제 선택")
selected = st.radio("주제 목록", topics, index=0)
if selected == "기타":
    custom = st.text_input("직접 입력하세요", key="custom_topic", placeholder="여기에 자신만의 주제를 입력하세요")
    chosen = custom.strip() if custom and custom.strip() else "(미입력)"
else:
    chosen = selected

st.write("---")
st.success(f"선택된 주제: {chosen}")

# 주제 선정칸 바로 아래에 8열 × 3행의 편집 가능한 표를 표시
st.subheader("주제 관련 표 (8열 × 3행)")
cols = [f"열{i}" for i in range(1, 9)]
data = [["" for _ in range(8)] for _ in range(3)]
df = pd.DataFrame(data, columns=cols)

if chosen and chosen != "(미입력)":
    st.caption(f"선택된 주제: {chosen} — 아래 표를 편집하세요.")
else:
    st.caption("(주제가 정해지면 표에 주제명을 반영해 설명을 추가할 수 있습니다)")

try:
    edited = st.data_editor(df, use_container_width=True)
except Exception:
    edited = st.experimental_data_editor(df, use_container_width=True)

st.write("(표는 8열×3행이며 직접 편집할 수 있습니다.)")

st.write("원하시면 편집된 표를 CSV로 저장하는 기능을 추가해 드릴게요.")
import streamlit as st
import pandas as pd

st.set_page_config(page_title="주제 선택 블랭크", layout="centered")
st.title("다음 중 하나의 주제를 선택하세요")
st.write("아래 항목 중 하나를 선택하세요. '기타'는 직접 입력할 수 있습니다.")

topics = [
    "일주일간 기온변화",
    "최근 5년간 키 변화",
    "일주일 간 소비 변화",
    "좋아하는 가수의 일주일간 차트 순위 변화",
    "기타",
]

# 레이아웃: 왼쪽에 단일 선택(라디오), 오른쪽에 편집 가능한 표
main_col, side_col = st.columns([3, 1])

with main_col:
    st.subheader("주제 선택")
    selected = st.radio("주제 목록", topics, index=0)
    if selected == "기타":
        custom = st.text_input("직접 입력하세요", key="custom_topic", placeholder="여기에 자신만의 주제를 입력하세요")
        chosen = custom.strip() if custom and custom.strip() else "(미입력)"
    else:
        chosen = selected

    st.write("---")
    st.success(f"선택된 주제: {chosen}")

with side_col:
    st.subheader("분석 표")
    if chosen and chosen != "(미입력)":
        df = pd.DataFrame([
            {
                "시간요소의 변화": f"{chosen}의 시간적 변화(예: 시계열, 주간/월간 패턴)",
                "조사 자료의 변화": f"{chosen}에 대한 자료/측정값 변화(예: 데이터 출처, 샘플 수)",
            }
        ])
        # st.data_editor는 최신 Streamlit에서 제공. 없으면 experimental_data_editor로 폴백.
        try:
            edited = st.data_editor(df, num_rows="dynamic")
        except Exception:
            edited = st.experimental_data_editor(df, num_rows="dynamic")
        st.write("(표는 편집 가능합니다. 변경 내용은 `edited` 변수에 반영됩니다.)")
    else:
        st.write("(선택된 주제가 없거나 '기타'가 미입력 상태이면 표가 표시되지 않습니다)")

st.write("원하시면 이 데이터를 저장하거나 시각화하는 기능도 추가해 드릴게요.")
import streamlit as st
import pandas as pd

st.set_page_config(page_title="주제 선택 블랭크", layout="centered")
st.title("다음 중 하나의 주제를 선택하세요")
st.write("아래 블랭크 중 하나를 선택해 주세요. '기타'는 직접 입력할 수 있습니다.")

topics = [
    "일주일간 기온변화",
    "최근 5년간 키 변화",
    "일주일 간 소비 변화",
    "좋아하는 가수의 일주일간 차트 순위 변화",
    "기타",
]

# 레이아웃: 왼쪽에 주제 선택, 오른쪽에 고정 표
main_col, side_col = st.columns([3, 1])

with main_col:
    st.subheader("주제 선택")
    for topic in topics:
        st.checkbox(f"{topic}", key=f"check_{topic}")
        if topic == "기타" and st.session_state.get(f"check_{topic}", False):
            st.text_input("직접 입력하세요", key="custom_topic", placeholder="여기에 자신만의 주제를 입력하세요")

    st.write("---")
    checked_topics = [t for t in topics if st.session_state.get(f"check_{t}", False)]
    if checked_topics:
        selected = checked_topics[0]
        if selected == "기타":
            chosen = st.session_state.get("custom_topic", "(미입력)")
        else:
            chosen = selected
        st.success(f"선택된 주제: {chosen}")
    else:
        st.info("주제를 선택하세요")

with side_col:
    st.subheader("분석 표")
    checked_topics = [t for t in topics if st.session_state.get(f"check_{t}", False)]
    if checked_topics:
        selected = checked_topics[0]
        if selected == "기타":
            chosen = st.session_state.get("custom_topic", "(미입력)")
        else:
            chosen = selected

        df = pd.DataFrame(
            [{
                "시간요소의 변화": f"{chosen}의 시간적 변화(예: 시계열, 주간/월간 패턴)",
                "조사 자료의 변화": f"{chosen}에 대한 자료/측정값 변화(예: 데이터 출처, 샘플 수)",
            }]
        )
        st.table(df)
    else:
        st.write("(선택된 주제가 없으면 표가 표시되지 않습니다)")

st.write("원하시면 이 데이터를 저장하거나 시각화하는 기능도 추가해 드릴게요.")
import streamlit as st

st.set_page_config(page_title="주제 선택 블랭크", layout="centered")
st.title("다음 중 하나의 주제를 선택하세요")
st.write("아래 블랭크 중 하나를 선택해 주세요. '기타'는 직접 입력할 수 있습니다.")

topics = [
    "일주일간 기온변화",
    "최근 5년간 키 변화",
    "일주일 간 소비 변화",
    "좋아하는 가수의 일주일간 차트 순위 변화",
    "기타",
]

cols = st.columns(5)
for idx, topic in enumerate(topics):
    with cols[idx]:
        checked = st.checkbox(f"**{topic}**", key=f"check_{topic}")
        if topic == "기타" and checked:
            st.text_input("직접 입력하세요", key="custom_topic", placeholder="여기에 자신만의 주제를 입력하세요")

st.write("---")

checked_topics = [topic for topic in topics if st.session_state.get(f"check_{topic}", False)]

if checked_topics:
    selected = checked_topics[0]
    if selected == "기타":
        chosen = st.session_state.get("custom_topic", "(미입력)")
    else:
        chosen = selected
    st.success(f"선택된 주제: {chosen}")
else:
    st.info("주제를 선택하세요")

st.write("원하시면 이 데이터를 저장하거나 시각화하는 기능도 추가해 드릴게요.")
