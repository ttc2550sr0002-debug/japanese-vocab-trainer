from pathlib import Path
import random
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Japanese Tech & N2 Vocab Trainer",
    page_icon="📘",
    layout="centered",
)
st.title("📘 Japanese Tech & N2 Vocab Trainer")
st.caption("IT・工学分野およびJLPT N2向け 単語学習・クイズアプリ")

DATA_PATH = Path("data/vocab.csv")


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
  return pd.read_csv(path)


if not DATA_PATH.exists():
  st.error(
      "`data/vocab.csv` が見つかりません。データファイルの配置を確認してください。"
  )
  st.stop()

df = load_data(DATA_PATH)

if "hard_words" not in st.session_state:
  st.session_state.hard_words = set()
if "card_idx" not in st.session_state:
  st.session_state.card_idx = 0
if "show_meaning" not in st.session_state:
  st.session_state.show_meaning = False
if "quiz_score" not in st.session_state:
  st.session_state.quiz_score = 0
if "quiz_total" not in st.session_state:
  st.session_state.quiz_total = 0
if "quiz_q_idx" not in st.session_state:
  st.session_state.quiz_q_idx = random.randint(0, len(df) - 1)
if "quiz_options" not in st.session_state:
  st.session_state.quiz_options = None

topics = ["すべて"] + sorted(df["chu_de"].dropna().unique().tolist())
selected_topic = st.sidebar.selectbox("📂 分野を選択", topics)
filtered_df = (
    df
    if selected_topic == "すべて"
    else df[df["chu_de"] == selected_topic].reset_index(drop=True)
)

st.sidebar.metric("対象単語数", len(filtered_df))
st.sidebar.metric("要復習リスト数", len(st.session_state.hard_words))

tab1, tab2, tab3 = st.tabs(
    ["🗂️ フラッシュカード", "✍️ 4択クイズ", "📊 単語一覧・復習CSV"]
)

with tab1:
  if len(filtered_df) == 0:
    st.warning("選択した分野に単語がありません。")
  else:
    idx = st.session_state.card_idx % len(filtered_df)
    row = filtered_df.iloc[idx]

    st.subheader(f"単語 ({idx + 1}/{len(filtered_df)}): {row['tu']}")
    st.caption(f"分野: {row['chu_de']}")

    col1, col2, col3 = st.columns(3)
    with col1:
      if st.button("👁️ 意味を表示 / 非表示", use_container_width=True):
        st.session_state.show_meaning = not st.session_state.show_meaning
    with col2:
      if st.button("➡️ 次の単語", use_container_width=True):
        st.session_state.card_idx = (idx + 1) % len(filtered_df)
        st.session_state.show_meaning = False
        st.rerun()
    with col3:
      is_hard = row["tu"] in st.session_state.hard_words
      label = "⭐ 要復習に登録済み" if is_hard else "☆ 要復習に追加"
      if st.button(label, use_container_width=True):
        if is_hard:
          st.session_state.hard_words.remove(row["tu"])
        else:
          st.session_state.hard_words.add(row["tu"])
        st.rerun()

    if st.session_state.show_meaning:
      st.info(f"**読み方:** {row['cach_doc']}  \n**意味:** {row['nghia']}")

with tab2:
  if len(df) < 4:
    st.warning("クイズを作成するには4件以上の単語データが必要です。")
  else:
    q_row = df.iloc[st.session_state.quiz_q_idx]
    if st.session_state.quiz_options is None:
      wrong_choices = df[df["tu"] != q_row["tu"]]["nghia"].sample(3).tolist()
      options = wrong_choices + [q_row["nghia"]]
      random.shuffle(options)
      st.session_state.quiz_options = options

    st.markdown(f"### 「**{q_row['tu']}**」（{q_row['cach_doc']}）の意味はどれ？")
    choice = st.radio(
        "選択肢:",
        st.session_state.quiz_options,
        key=f"radio_{st.session_state.quiz_total}",
    )

    c1, c2 = st.columns(2)
    with c1:
      if st.button("✅ 回答を確認"):
        st.session_state.quiz_total += 1
        if choice == q_row["nghia"]:
          st.session_state.quiz_score += 1
          st.success("正解です！")
        else:
          st.error(f"不正解です。正解: **{q_row['nghia']}**")
          st.session_state.hard_words.add(q_row["tu"])
    with c2:
      if st.button("🔄 次の問題"):
        st.session_state.quiz_q_idx = random.randint(0, len(df) - 1)
        st.session_state.quiz_options = None
        st.rerun()

    st.write(
        f"**現在のスコア:** {st.session_state.quiz_score} /"
        f" {st.session_state.quiz_total}"
    )

with tab3:
  st.dataframe(filtered_df, use_container_width=True)
  if st.session_state.hard_words:
    hard_df = df[df["tu"].isin(st.session_state.hard_words)]
    st.markdown("#### 要復習単語リスト")
    st.dataframe(hard_df, use_container_width=True)
    csv_bytes = hard_df.to_csv(index=False, encoding="utf-8-sig").encode(
        "utf-8-sig"
    )
    st.download_button(
        label="📥 要復習リストをダウンロード (.csv)",
        data=csv_bytes,
        file_name="review_words.csv",
        mime="text/csv",
    )