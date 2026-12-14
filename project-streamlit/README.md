streamlit
import streamlit as st

st.set_page_config(page_title="Student Marks", page_icon="📚")

st.title("📚 Student Marks Management")
st.write("Enter student details and marks.")

name = st.text_input("Student Name")
roll_no = st.text_input("Roll Number")

st.subheader("Enter Subject Marks")

maths = st.number_input("Maths", min_value=0, max_value=100, step=1, key="maths")
python = st.number_input("Python", min_value=0, max_value=100, step=1, key="python")
english = st.number_input("English", min_value=0, max_value=100, step=1, key="english")

if st.button("Calculate Result"):
    if name and roll_no:
        total = maths + python + english
        average = total / 3

        st.success("Student Details Submitted!")
        st.write("Student Name:", name)
        st.write("Roll Number:", roll_no)
        st.write("Total Marks:", total)
        st.write("Average:", round(average, 2))

        if average >= 50:
            st.success("Result: PASS")
        else:
            st.error("Result: FAIL")
    else:
        st.warning("Please enter student name and roll number.")