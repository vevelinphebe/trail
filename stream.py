import streamlit as st
import pandas as pd 

st.title("Student Management System")
st.subheader("Enter the following details to add a student")

name = st.text_input("Name")
roll_number = st.number_input("Roll Number", min_value=1, max_value=1000, step=1)
age = st.number_input("Age", min_value=1, max_value=100, step=1)

st.divider()

# Store students data
if "students" not in st.session_state:
    st.session_state["students"] = []

# Add student with validation
if st.button("Add Student"):
    if name.strip() == "":
        st.warning("⚠️ Please enter the student name")
    else:
        student_data = {
            "Name": name,
            "Roll Number": roll_number,
            "Age": age
        }
        st.session_state["students"].append(student_data)
        st.success("Student added successfully!")

st.divider()

# Delete student
if st.session_state["students"]:
    st.subheader("Delete Student")

    roll_to_delete = st.number_input(
        "Enter Roll Number to delete",
        min_value=1,
        max_value=1000,
        step=1,
        key="delete_roll"
    )

    if st.button("Delete Student"):
        st.session_state["students"] = [
            student for student in st.session_state["students"]
            if student["Roll Number"] != roll_to_delete
        ]
        st.success(f"Student with Roll Number {roll_to_delete} deleted")

st.divider()

# Display students list
if st.session_state["students"]:
    st.subheader("Student List (Updated)")
    df = pd.DataFrame(st.session_state["students"])
    st.table(df)
else:
    st.info("No students available.")
