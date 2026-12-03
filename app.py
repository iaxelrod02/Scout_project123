import streamlit as st
from openai import OpenAIError
from pathlib import Path
from Scout_step5 import ask_scout, create_chat_history


st.set_page_config(page_title="Scout", page_icon="💬")


images_folder = Path(__file__).resolve().parent / "images"

st.sidebar.image(
    str(images_folder / "the_keepsake.svg"),
    width=220,
)


st.image(
    str(images_folder / "scout_icon.svg"),
    width=80,
)

st.title("Scout")
st.caption("Your Keepsake business analyst")

if "scout_history" not in st.session_state:
    st.session_state.scout_history = create_chat_history()

if st.sidebar.button("New chat"):
    st.session_state.scout_history = create_chat_history()
    st.rerun()

for message in st.session_state.scout_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_prompt = st.chat_input("Ask Scout a question...")

if user_prompt and user_prompt.strip():
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Commit the updated history only after Scout replies successfully.
    updated_history = st.session_state.scout_history.copy()

    try:
        with st.spinner("Scout is thinking..."):
            reply = ask_scout(updated_history, user_prompt)
    except OpenAIError as error:
        st.error(f"Scout could not complete the OpenAI request: {error}")
    except (OSError, ValueError) as error:
        st.error(f"Scout could not complete the request: {error}")
    else:
        st.session_state.scout_history = updated_history

        with st.chat_message("assistant"):
            st.markdown(reply)