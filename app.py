import streamlit as st

st.title("Streamlit TODO App")

# タスクリストをsession_stateに初期化
if "tasks" not in st.session_state:
    st.session_state["tasks"] = []


def add_task():
    """入力欄のテキストをタスクリストに追加し、入力欄をクリアする"""
    new_task = st.session_state["new_task"].strip()
    if new_task:
        st.session_state["tasks"].append({"text": new_task, "done": False})
    # 追加後に入力欄をクリア（重複追加防止）
    st.session_state["new_task"] = ""


st.text_input("タスクを入力してください", key="new_task")
st.button("追加", on_click=add_task)

st.subheader("タスクリスト")
if st.session_state["tasks"]:
    for task in st.session_state["tasks"]:
        st.write(f"- {task['text']}")
else:
    st.write("タスクがありません")
