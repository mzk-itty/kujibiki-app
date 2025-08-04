import streamlit as st
import random
import time
from PIL import Image
import base64
from io import BytesIO

st.set_page_config(page_title="くじ引きアプリ", page_icon="🎲", layout="wide")

# ===============================
# ✅ 【変更ポイント①】画像サイズ
BANNER_WIDTH = 1000
# ===============================

# --- バナー画像をBase64化 ---
original_img = Image.open("banner.png")
buffer = BytesIO()
original_img.save(buffer, format="PNG")
img_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

# --- バナー表示 ---
st.markdown(f"""
<div style="display:flex; justify-content:center; padding-top:50px;">
    <img src="data:image/png;base64,{img_base64}" style="width:{BANNER_WIDTH}px; height:auto;">
</div>
""", unsafe_allow_html=True)

# --- ✅ サイドバーに範囲設定（スタッフ専用） ---
st.sidebar.header("レクリーダー設定用")
ranges_input = st.sidebar.text_input("抽選番号範囲（例：1-20,23-40,50-80）", "1-50")

def parse_ranges(input_text):
    numbers = set()
    for part in input_text.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            numbers.update(range(int(start), int(end)+1))
        else:
            numbers.add(int(part))
    return sorted(numbers)

# 初期化
if "numbers" not in st.session_state:
    st.session_state.numbers = parse_ranges(ranges_input)
if "history" not in st.session_state:
    st.session_state.history = []

# ✅ 範囲更新ボタン（サイドバー内）
if st.sidebar.button("抽選番号を更新"):
    st.session_state.numbers = parse_ranges(ranges_input)
    st.session_state.history = []

# --- CSS ---
st.markdown("""
    <style>
    .block-container { padding: 0rem; max-width: 100%; }
    .tight-content { margin-top: 10px; text-align: center; }
    div.stButton > button {
        background: linear-gradient(90deg, #ff7f50, #ff4500);
        color: white; font-size: 24px; font-weight: bold;
        border-radius: 10px; padding: 14px 28px; border: none;
        box-shadow: 1px 3px 6px rgba(0,0,0,0.3);
        cursor: pointer;
    }
    div.stButton { text-align: center; margin-bottom: 10px; }
    .history-title {
        font-size: 28px; font-weight: bold; color: #333;
        margin-top: 20px; margin-bottom: 8px; text-align: center;
    }
    .history-container {
        display: flex; flex-wrap: wrap; justify-content: center;
    }
    .history-card {
        background-color: #f0f8ff; border: 2px solid #4a90e2;
        border-radius: 8px; padding: 6px 14px; margin: 4px;
        font-size: 22px; font-weight: bold; color: #333;
        min-width: 50px; text-align: center;
        box-shadow: 1px 1px 3px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="tight-content">', unsafe_allow_html=True)

# ✅ 抽選ボタン（メイン画面）
start_button = st.button("抽選スタート！")

if start_button:
    if st.session_state.numbers:
        placeholder = st.empty()

        total_frames = 60
        slow_down_start = 36

        for i in range(total_frames):
            num = random.choice(st.session_state.numbers)
            placeholder.markdown(
                f"<h1 style='text-align:center; color:red; font-size:200px; margin:0;'>{num}</h1>",
                unsafe_allow_html=True
            )
            if i < slow_down_start:
                time.sleep(0.05)
            else:
                time.sleep(0.12 + (i - slow_down_start) * 0.02)

        result = random.choice(st.session_state.numbers)
        st.session_state.numbers.remove(result)
        st.session_state.history.append(result)

        placeholder.markdown(
            f"<h1 style='text-align:center; color:green; font-size:200px; margin:0;'>🎊 {result} 🎊</h1>",
            unsafe_allow_html=True
        )
    else:
        st.warning("すべての番号が出ました！")

# ✅ 履歴（カード風）
if st.session_state.history:
    st.markdown("<div class='history-title'>📜 当選番号</div>", unsafe_allow_html=True)
    cards_html = "".join([f"<div class='history-card'>{num}</div>" for num in st.session_state.history])
    st.markdown(f"<div class='history-container'>{cards_html}</div>", unsafe_allow_html=True)
