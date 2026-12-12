import hmac
import streamlit as st

st.set_page_config(page_title="Ali's AI Projects", page_icon="🚀", layout="centered")

# (button text, link, icon)
PROJECTS = [
    ("Project 1: Garbage Classification AI", "https://garbage-classification-ai-by-ali.streamlit.app/", "♻️"),
    ("Project 2: SarcasmSense (Sarcasm Detection, RNN vs LSTM)", "https://sarcasmsense.streamlit.app/", "🗞️"),
]


def credentials_ok(user: str, pwd: str) -> bool:
    """Username/password live in Streamlit Secrets, never in the public code."""
    try:
        real_user, real_pwd = st.secrets["auth"]["username"], st.secrets["auth"]["password"]
    except Exception:
        st.error("Login is not configured yet. Add [auth] username and password in Streamlit Secrets.")
        return False
    return hmac.compare_digest(user.encode(), real_user.encode()) and hmac.compare_digest(pwd.encode(), real_pwd.encode())


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Login")
    st.caption("Rana Ali Husnain | AI Projects")
    with st.form("login"):
        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login", type="primary", use_container_width=True)
    if submitted:
        if credentials_ok(user, pwd):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Wrong username or password.")
else:
    st.title("🚀 My AI Projects")
    st.write("Choose a project to open:")
    for text, url, icon in PROJECTS:
        st.link_button(f"{icon}  {text}", url, type="primary", use_container_width=True)
    st.divider()
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
