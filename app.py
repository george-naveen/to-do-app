import streamlit as st
from services.todo_service import create_task

st.title("To-Do List")

with st.form("task_form", clear_on_submit=True):
    title = st.text_input("Enter task:")
    priority = st.selectbox("Priority:", ["low", "medium", "high"])
    submitted = st.form_submit_button("Add Task")

if submitted:
    try:
        create_task(title, priority)
        st.success(f"Task '{title}' ({priority} priority) added")
    except ValueError as exc:
        st.error(str(exc))