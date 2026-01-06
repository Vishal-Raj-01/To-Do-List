import streamlit as st
import pandas as pd
import os


st.title("✅ To-Do List App")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Function to save tasks to CSV
def save_tasks():
    df = pd.DataFrame(st.session_state.tasks)
    df.to_csv("tasks.csv", index=False)

# Function to load tasks from CSV
def load_tasks():
    if os.path.exists("tasks.csv") and os.path.getsize("tasks.csv") > 0:
        df = pd.read_csv("tasks.csv")
        st.session_state.tasks = df.to_dict("records")
    else:
        st.session_state.tasks = []

# Load tasks at startup
load_tasks()

# Input fields
with st.form("task_form"):
    new_task = st.text_input("Enter a new task:")
    due_date = st.date_input("Due Date")
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    submitted = st.form_submit_button("Add Task")

    if submitted:
        if new_task.strip() != "":
            st.session_state.tasks.append(
                {"task": new_task, "done": False, "due": str(due_date), "priority": priority}
            )
            save_tasks()
            st.success(f"Added: {new_task}")
        else:
            st.warning("Please enter a valid task.")

# Task filter
filter_option = st.radio("Filter tasks:", ["All", "Completed", "Pending"])

# Display tasks
st.subheader("Your Tasks")
for i, task in enumerate(st.session_state.tasks):
    if filter_option == "Completed" and not task["done"]:
        continue
    if filter_option == "Pending" and task["done"]:
        continue

    col1, col2, col3, col4, col5 = st.columns([0.05, 0.4, 0.2, 0.2, 0.15])

    with col1:
        st.session_state.tasks[i]["done"] = st.checkbox(
            "", value=task["done"], key=f"task_{i}"
        )
    with col2:
        if task["done"]:
            st.write(f"~~{task['task']}~~")
        else:
            st.write(task["task"])
    with col3:
        st.write(f"📅 {task['due']}")
    with col4:
        st.write(f"🔥 {task['priority']}")
    with col5:
        if st.button("🗑️", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            save_tasks()
            st.experimental_rerun()


done_count = sum(1 for t in st.session_state.tasks if t["done"])
pending_count = len(st.session_state.tasks) - done_count
st.info(f"✅ Completed: {done_count} | ⏳ Pending: {pending_count}")


if st.button("Save All Tasks"):
    save_tasks()
    st.success("Tasks saved successfully!")
