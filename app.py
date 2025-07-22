# app.py
import streamlit as st
import pandas as pd
import random

COLS_EXPECTED = ["問題", "正解", "選択肢1", "選択肢2", "選択肢3", "選択肢4"]

def init_state():
    for k, v in {
        "quiz_list": [],
        "current": 0,
        "score": 0,
        "answered": False,
        "selected": None,
    }.items():
        st.session_state.setdefault(k, v)

def build_quiz(df: pd.DataFrame, n_questions: int):
    # 列が足りなければ先頭6列を使って列名を上書き
    if not set(COLS_EXPECTED).issubset(df.columns):
        df = df.iloc[:, :6]
        df.columns = COLS_EXPECTED

    if len(df) < n_questions:
        st.warning(f"問題数({len(df)}) < 指定数({n_questions}) のため全件出題します。")
        n_questions = len(df)

    sampled = df.sample(n_questions, random_state=random.randrange(0, 10**9))
    quiz = []
    for _, r in sampled.iterrows():
        choices = [r["選択肢1"], r["選択肢2"], r["選択肢3"], r["選択肢4"]]
        random.shuffle(choices)
        quiz.append({
            "問題": r["問題"],
            "正解": r["正解"],
            "choices": choices
        })
    return quiz

def show_question():
    q = st.session_state.quiz_list[st.session_state.current]

    st.markdown(f"**Q{st.session_state.current+1}. {q['問題']}**")
    disabled = st.session_state.answered

    st.session_state.selected = st.radio(
        "選択肢",
        q["choices"],
        index=None,
        disabled=disabled,
        key=f"radio_{st.session_state.current}"
    )

    col1, col2, _ = st.columns([1, 1, 4])

    if not st.session_state.answered:
        with col1:
            st.button("回答する",
                      disabled=(st.session_state.selected is None),
                      on_click=check_answer)
    else:
        with col1:
            st.button("次の問題へ", on_click=next_question)
        with col2:
            st.button("終了する", on_click=finish_quiz)

def check_answer():
    q = st.session_state.quiz_list[st.session_state.current]
    st.session_state.answered = True
    if st.session_state.selected == q["正解"]:
        st.success("正解！")
        st.session_state.score += 1
    else:
        st.error(f"不正解… 正解は「{q['正解']}」でした。")

def next_question():
    st.session_state.current += 1
    st.session_state.answered = False
    st.session_state.selected = None
    if st.session_state.current >= len(st.session_state.quiz_list):
        finish_quiz()

def finish_quiz():
    st.balloons()
    st.write("### クイズ終了！")
    st.write(f"あなたの正解数: **{st.session_state.score} / {len(st.session_state.quiz_list)}**")
    if st.button("最初に戻る"):
        reset_all()

def reset_all():
    for k in ["quiz_list", "current", "score", "answered", "selected"]:
        st.session_state.pop(k, None)

def main():
    st.set_page_config(page_title="BDSクイズアプリ", page_icon="🎯")
    st.title("BDSクイズアプリ（Streamlit）")
    st.caption("CSVをアップロードしてクイズを開始します。列名：問題 / 正解 / 選択肢1〜4")

    init_state()

    # まだクイズ未生成
    if not st.session_state.quiz_list:
        file = st.file_uploader("クイズCSVをアップロード", type="csv")
        n_questions = st.slider("出題数", 1, 50, 10, 1)

        if file is not None:
            try:
                df = pd.read_csv(file)
            except UnicodeDecodeError:
                df = pd.read_csv(file, encoding="cp932")

            st.dataframe(df.head())  # 確認用
            if st.button("クイズ開始"):
                st.session_state.quiz_list = build_quiz(df, n_questions)
                st.experimental_rerun()
        else:
            st.info("CSVをアップしてください。")

    # クイズ中
    else:
        show_question()

if __name__ == "__main__":
    main()