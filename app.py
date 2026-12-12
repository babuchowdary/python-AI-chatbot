import os

import streamlit as st


# Chatbot Creator Details
CREATOR_NAME = "Babu P"

def check_creator_question(message):
    message = message.lower()

    creator_questions = [
        "who invented you",
        "who created you",
        "who made you",
        "who is your developer",
        "who developed you",
        "who is your creator"
    ]

    if any(question in message for question in creator_questions):
        return f"I was created by {CREATOR_NAME}, the developer of this AI chatbot!"
    print("CREATOR TEST:", check_creator_question("who invented you"))
    print("CREATOR NAME:", CREATOR_NAME)

    return None

from dotenv import load_dotenv

from chatbot import get_ai_response
from database import (
    create_database,
    create_user,
    check_user,
    save_message,
    get_messages,
    clear_message
)
from pdf_reader import extract_text_from_pdf
from image_reader import extract_text_image
from translator import translate_text


# ==================================================
# LOAD ENVIRONMENT VARIABLES
# ==================================================

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Python AI Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ==================================================
# DATABASE
# ==================================================

create_database()


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown(
    """
    <style>
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: gray;
        margin-bottom: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# SESSION STATE
# ==================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

if "image_text" not in st.session_state:
    st.session_state.image_text = ""


# ==================================================
# LOGIN / REGISTER PAGE
# ==================================================

def login_page():

    st.markdown(
        '<div class="main-title">🤖 Python AI Chatbot</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'AI Chatbot Project Using Python'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    login_tab, register_tab = st.tabs(
        ["🔐 Login", "📝 Register"]
    )


    # ==================================================
    # LOGIN
    # ==================================================

    with login_tab:

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            if not username or not password:

                st.warning(
                    "Please enter username and password."
                )

            elif check_user(username, password):

                st.session_state.logged_in = True
                st.session_state.username = username

                try:

                    saved_messages = get_messages(username)

                    st.session_state.messages = []

                    for role, message in saved_messages:

                        st.session_state.messages.append(
                            {
                                "role": role,
                                "content": message
                            }
                        )

                except Exception:

                    st.session_state.messages = []

                st.success(
                    "Login successful!"
                )

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )


    # ==================================================
    # REGISTER
    # ==================================================

    with register_tab:

        new_username = st.text_input(
            "Create Username",
            key="register_username"
        )

        new_password = st.text_input(
            "Create Password",
            type="password",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button(
            "Create Account",
            use_container_width=True
        ):

            if not new_username or not new_password:

                st.warning(
                    "Please enter username and password."
                )

            elif new_password != confirm_password:

                st.error(
                    "Passwords do not match."
                )

            else:

                try:

                    success = create_user(
                        new_username,
                        new_password
                    )

                    if success:

                        st.success(
                            "Account created successfully. "
                            "Please login."
                        )

                    else:

                        st.error(
                            "Username already exists."
                        )

                except Exception as e:

                    st.error(
                        f"Registration error: {e}"
                    )


# ==================================================
# CHATBOT PAGE
# ==================================================

def chatbot_page():

    username = st.session_state.username


    # ==================================================
    # SIDEBAR
    # ==================================================

    with st.sidebar:

        st.title("⚙️ Settings")

        st.write(
            f"👤 Logged in as: **{username}**"
        )

        st.divider()


        # ==================================================
        # DARK MODE
        # ==================================================

        dark_mode = st.checkbox(
            "🌙 Dark Mode"
        )

        if dark_mode:

            st.markdown(
                """
                <style>
                .stApp {
                    background-color: #111111;
                    color: white;
                }

                [data-testid="stSidebar"] {
                    background-color: #222222;
                }
                </style>
                """,
                unsafe_allow_html=True
            )

        st.divider()


        # ==================================================
        # LANGUAGE
        # ==================================================

        st.subheader("🌐 Translation")

        language = st.selectbox(
            "Choose language",
            [
                "English",
                "Hindi",
                "Telugu",
                "Tamil",
                "Kannada",
                "Malayalam"
            ]
        )

        st.divider()


        # ==================================================
        # PDF READER
        # ==================================================

        st.subheader("📄 PDF Reader")

        pdf_file = st.file_uploader(
            "Upload PDF",
            type=["pdf"],
            key="pdf_uploader"
        )

        if pdf_file:

            if st.button(
                "Read PDF",
                use_container_width=True
            ):

                try:

                    pdf_text = extract_text_from_pdf(
                        pdf_file
                    )

                    st.session_state.pdf_text = pdf_text

                    st.success(
                        "PDF loaded successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Error reading PDF: {e}"
                    )

        if st.session_state.pdf_text:

            with st.expander("📄 View PDF Text"):

                st.text_area(
                    "Extracted PDF text",
                    st.session_state.pdf_text,
                    height=200
                )

        st.divider()


        # ==================================================
        # IMAGE OCR
        # ==================================================

        st.subheader("🖼️ Image OCR")

        image_file = st.file_uploader(
            "Upload Image",
            type=["png", "jpg", "jpeg"],
            key="image_uploader"
        )

        if image_file:

            if st.button(
                "Read Image",
                use_container_width=True
            ):

                try:

                    image_text = extract_text_image(
                        image_file
                    )

                    st.session_state.image_text = image_text

                    st.success(
                        "Image text extracted successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Error reading image: {e}"
                    )

        if st.session_state.image_text:

            with st.expander("🖼️ View Image Text"):

                st.text_area(
                    "Extracted image text",
                    st.session_state.image_text,
                    height=200
                )

        st.divider()


        # ==================================================
        # CLEAR CHAT
        # ==================================================

        if st.button(
            "🗑️ Clear Chat",
            use_container_width=True
        ):

            try:

                clear_message(username)

                st.session_state.messages = []

                st.success(
                    "Chat cleared successfully!"
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Could not clear chat: {e}"
                )


        # ==================================================
        # LOGOUT
        # ==================================================

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.logged_in = False
            st.session_state.username = ""
            st.session_state.messages = []
            st.session_state.pdf_text = ""
            st.session_state.image_text = ""

            st.rerun()


    # ==================================================
    # MAIN HEADER
    # ==================================================

    st.markdown(
        '<div class="main-title">'
        '🤖 Python AI Chatbot'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Ask questions, upload PDFs/images and chat with AI'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()


    # ==================================================
    # DISPLAY CHAT HISTORY
    # ==================================================

    for message in st.session_state.messages:

        role = message.get("role")
        content = message.get("content", "")

        if role in ["user", "assistant"]:

            with st.chat_message(role):

                st.markdown(content)


    
    # ==================================================
    # CHAT INPUT
    # ==================================================

    user_input = st.chat_input("Type your message here...")

    if user_input:

        # Save user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            save_message(username, "user", user_input)
        except Exception as e:
            st.warning(f"Could not save user message: {e}")

        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)

        # ==================================================
        # AI RESPONSE
        # ==================================================

        creator_answer = check_creator_question(user_input)

        if creator_answer is not None:
            response = creator_answer
        else:
            try:
                response = get_ai_response(user_input)
                if response is None:
                    response = "The AI returned an empty response."
                else:
                    response = str(response)
            except Exception as e:
                response = f"AI ERROR: {type(e).__name__}: {e}"

        # ==================================================
        # TRANSLATION
        # ==================================================

        if language != "English":
            try:
                translated_response = translate_text(
                    response,
                    language
                )

                if translated_response:
                    response = translated_response

            except Exception as e:
                st.warning(f"Translation failed: {e}")

        # ==================================================
        # DISPLAY AI RESPONSE
        # ==================================================

        with st.chat_message("assistant"):
            st.markdown(response)

        # ==================================================
        # SAVE AI RESPONSE
        # ==================================================

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        try:
            save_message(username, "assistant", response)
        except Exception as e:
            st.warning(f"Could not save AI response: {e}")


# ==================================================
# APP ROUTER
# ==================================================

if st.session_state.logged_in:
    chatbot_page()
else:
    login_page()
