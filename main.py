import streamlit as st
import pandas as pd

# =========================
#  ① ページ設定
# =========================
st.set_page_config(
    page_title="生活ログ × 集中度",
    layout="wide",
)

st.title("生活ログから集中度を眺めるアプリ（後期成果物）")
st.caption("※ モデルの学習は Colab で実施。ここでは CSV を読み込んで可視化だけ行う。")

# =========================
#  ② データ読み込み
# =========================
CSV_PATH = "1_15後期成果物 - 固定シート.csv"  # フォルダ左にある CSV 名と合わせる

@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

df = load_data(CSV_PATH)

st.subheader("① データの中身")
st.write("先頭5行だけ表示：")
st.dataframe(df.head())

# =========================
#  ③ 基本統計量
# =========================
st.subheader("② 基本統計量（ざっくり傾向）")
st.write(df.describe())

# =========================
#  ④ 簡単なグラフ
# =========================
st.subheader("③ 簡単なグラフ")

tab1, tab2 = st.tabs(["睡眠・勉強と集中度", "スマホ時間と集中度"])

with tab1:
    st.write("睡眠時間・勉強時間・集中度の推移")
    st.line_chart(df[["sleep_hours", "study_hours", "focus_score"]])

with tab2:
    st.write("スマホ時間と集中度の推移")
    st.line_chart(df[["phone_hours", "focus_score"]])

st.caption("※ 回帰モデル（線形回帰・ランダムフォレスト）は Colab のノートブックで実行済み。")