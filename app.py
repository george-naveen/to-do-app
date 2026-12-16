import streamlit as st
from database.storage import SQLiteStorage
from services.todo_service import TodoService

storage = SQLiteStorage("data/todos.db")
service = TodoService(storage)

st.title("To-Do List")

with st.form("task_form", clear_on_submit=True):
    title = st.text_input("Enter task:")
    priority = st.selectbox("Priority:", ["low", "medium", "high"])
    submitted = st.form_submit_button("Add Task")

if submitted:
    service.add_task(title, priority)
    st.success(f"Task '{title}' ({priority} priority) scheduled")