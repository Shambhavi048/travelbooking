import streamlit as st
from utils.db import add_user, validate_user, get_all_users, create_booking, get_user_bookings
from utils.ui_helpers import show_header, admin_ui, user_ui

st.set_page_config(page_title="Travel Booking App", page_icon="🌍", layout="wide")

show_header()

menu = ["Login", "About"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Login":
    st.sidebar.header("🔐 Login")
    role = st.sidebar.radio("Login as:", ["Admin", "User"])
    username = st.sidebar.text_input("Username")
    password = st.sidebar.text_input("Password", type="password")
    login_btn = st.sidebar.button("Login")

    if login_btn:
        user = validate_user(username, password, role.lower())
        if user:
            st.session_state["user"] = user
            st.session_state["role"] = role
            st.experimental_rerun()
        else:
            st.error("❌ Invalid username or password.")

# Logged-in state
if "user" in st.session_state:
    user = st.session_state["user"]
    role = st.session_state["role"]

    st.sidebar.success(f"✅ Logged in as {user['username']} ({role})")
    logout_btn = st.sidebar.button("Logout")

    if logout_btn:
        st.session_state.clear()
        st.experimental_rerun()

    if role == "Admin":
        admin_ui(add_user, get_all_users)
    else:
        user_ui(user["username"], create_booking, get_user_bookings)

elif choice == "About":
    st.title("🌎 About Travel Booking App")
    st.write("""
    Welcome to the **Travel Booking App**, your all-in-one travel management platform.
    - 👨‍💼 Admins can manage user accounts.
    - 🧳 Users can plan and book their dream trips.
    - ☁️ Data securely stored in MongoDB Atlas.
    - 💾 Built using Streamlit and Python.
    """)
