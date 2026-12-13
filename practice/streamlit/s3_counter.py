"""
🔴 HARD · Exercise S3: Counter with reset
Task: two buttons, +1 and Reset. The count must NOT reset by itself when you click.

1. Copy the code from 03-PRACTICE.md, Exercise S3, below this box, and read "How it works".
2. Run it (terminal in the practice/streamlit folder):
       streamlit run s3_counter.py
3. "Your turn": add the -1 button from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
# Put the code from the guide here (start with: import streamlit as st).
import streamlit as st

st.title("🔢 Counter Application")

# Initialize counter
if "count" not in st.session_state:
    st.session_state.count = 0

# Functions
def increase():
    st.session_state.count += 1

def decrease():
    st.session_state.count -= 1

def reset():
    st.session_state.count = 0

# Display count
st.metric("Current Count", st.session_state.count)

# Buttons
col1, col2, col3 = st.columns(3)

with col1:
    st.button("+1", on_click=increase, use_container_width=True)

with col2:
    st.button("-1", on_click=decrease, use_container_width=True)

with col3:
    st.button("Reset", on_click=reset, use_container_width=True)