import streamlit as st
import requests
from datetime import datetime

# --- Configuration ---
API_BASE_URL = "http://127.0.0.1:8000"  # Adjust if your backend runs on a different port

# --- Session State Management ---
if "access_token" not in st.session_state:
    st.session_state.access_token = None

if "user_info" not in st.session_state:
    st.session_state.user_info = None

def logout():
    st.session_state.access_token = None
    st.session_state.user_info = None
    st.rerun()

# --- API Helpers ---
def get_auth_headers():
    if st.session_state.access_token:
        return {"Authorization": f"Bearer {st.session_state.access_token}"}
    return {}

# --- UI Components ---

def sidebar_nav():
    st.sidebar.title("📸 ImageKit App")
    
    if st.session_state.access_token:
        st.sidebar.success("✅ Logged In")
        menu = ["Home", "Create Post", "My Posts"]
        choice = st.sidebar.radio("Navigation", menu)
        st.sidebar.divider()
        if st.sidebar.button("Logout"):
            logout()
        return choice
    else:
        st.sidebar.info("👋 Please Log In")
        menu = ["Home", "Login", "Signup"]
        choice = st.sidebar.radio("Navigation", menu)
        return choice

def page_home():
    st.title("Welcome to ImageKit App 🚀")
    st.markdown("""
    This is a secure image sharing platform built with **FastAPI** and **Streamlit**.
    
    ### Features:
    - 🔐 **Secure Auth**: JWT-based login and signup.
    - 🖼️ **Image Hosting**: Powered by ImageKit.io.
    - 📱 **Interactive UI**: Manage your posts easily.
    
    👈 **Use the sidebar to navigate!**
    """)

def page_signup():
    st.header("Create an Account")
    
    with st.form("signup_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Sign Up")
    
    if submitted:
        try:
            # Adjust endpoint based on your actual backend routes (e.g., /users/ or /auth/signup)
            res = requests.post(f"{API_BASE_URL}/auth/signup", json={"email": email, "password": password})
            if res.status_code == 201 or res.status_code == 200:
                st.success("Account created! Please log in.")
            else:
                st.error(f"Error: {res.text}")
        except Exception as e:
            st.error(f"Connection error: {e}")

def page_login():
    st.header("Login")
    
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log In")
    
    if submitted:
        try:
            # Standard FastAPI OAuth2 endpoint is often /token or /auth/login
            # Sending as form data is standard for OAuth2PasswordRequestForm
            data = {"username": email, "password": password}
            res = requests.post(f"{API_BASE_URL}/auth/login", data=data)
            
            if res.status_code == 200:
                token_data = res.json()
                st.session_state.access_token = token_data.get("access_token")
                st.success("Logged in successfully!")
                st.rerun()
            else:
                st.error("Invalid credentials")
        except Exception as e:
            st.error(f"Connection error: {e}")

def page_create_post():
    st.header("Create New Post")
    
    with st.form("create_post_form"):
        caption = st.text_input("Caption")
        uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])
        submitted = st.form_submit_button("Post")
    
    if submitted:
        if not uploaded_file:
            st.warning("Please upload an image.")
            return
        if not caption:
            st.warning("Please enter a caption.")
            return
            
        with st.spinner("Uploading..."):
            try:
                files = {"image": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                # Some backends expect caption as query param or form data depending on implementation
                # Here we assume query param or form data alongside file
                data = {"caption": caption}
                params = {"title": caption}
                
                res = requests.post(
                    f"{API_BASE_URL}/posts", 
                    headers=get_auth_headers(),
                    files=files,
                    data=data,
                    params=params
                )
                
                if res.status_code == 201 or res.status_code == 200:
                    st.success("Post created successfully!")
                    st.balloons()
                else:
                    st.error(f"Failed to create post: {res.text}")
            except Exception as e:
                st.error(f"Error: {e}")

def page_my_posts():
    st.header("My Posts")
    # Assuming an endpoint to get current user's posts exists, or we filter the main feed
    # Often: GET /posts/me or GET /posts?user_id=...
    # For this example, we'll try a hypothetical /posts/me endpoint
    try:
        res = requests.get(f"{API_BASE_URL}/posts/me", headers=get_auth_headers())
        if res.status_code == 404:
            st.warning("Endpoint /posts/me not found.")
            return
            
        if res.status_code == 200:
            posts = res.json()
            if not posts:
                st.info("No posts found.")
            
            # Grid Layout
            cols = st.columns(2)
            for idx, post in enumerate(posts):
                with cols[idx % 2]:
                    with st.container(border=True):
                        image_url = post.get("image_url") or post.get("file_url")
                        if image_url:
                            st.image(image_url, use_container_width=True)
                        
                        st.subheader(post.get("caption") or post.get("title") or "No Caption")
                        
                        post_id = post.get("id") or post.get("post_id") or post.get("_id")
                        
                        col_a, col_b = st.columns([1, 1])
                        with col_a:
                            if st.button("🗑️ Delete", key=f"del_{post_id}_{idx}", type="primary"):
                                if post_id:
                                    requests.delete(f"{API_BASE_URL}/posts/{post_id}", headers=get_auth_headers())
                                    st.rerun()
                                else:
                                    st.error("ID missing")
                        with col_b:
                            with st.expander("🔍 Data"):
                                st.json(post)

    except Exception as e:
        st.error(f"Error: {e}")

# --- Main App Loop ---
def main():
    choice = sidebar_nav()
    
    if choice == "Home":
        page_home()
    elif choice == "Signup":
        page_signup()
    elif choice == "Login":
        page_login()
    elif choice == "Create Post":
        page_create_post()
    elif choice == "My Posts":
        page_my_posts()

if __name__ == "__main__":
    main()