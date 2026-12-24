
import streamlit as st
from src.agent import chat_with_agent
from src.menu import load_menu

st.set_page_config(
    page_title="Crystal Restaurant",
    page_icon="🍽️",
    layout="wide"
)

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "quick_prompt" not in st.session_state:
    st.session_state.quick_prompt = None


# Sidebar
with st.sidebar:
    st.title("🍽️ Crystal Restaurant")
    st.write("Your AI Food Assistant")

    st.divider()
    st.subheader("Our Services")

    if st.button("🍔 Place Food Order", use_container_width=True):
        st.session_state.quick_prompt = "I want to place a food order."

    if st.button("📅 Book a Table", use_container_width=True):
        st.session_state.quick_prompt = "I want to book a table."

    if st.button("📖 Explore Menu", use_container_width=True):
        st.session_state.quick_prompt = "Show me your complete food menu."

    if st.button("🧾 Order History", use_container_width=True):
        st.session_state.quick_prompt = "I want to check my previous orders."

    st.divider()

    st.subheader("Our Menu")

    menu = load_menu()

    for category, items in menu["categories"].items():
        with st.expander(category):
            for item in items:
                st.write(f"**{item['name']}**")
                st.write(f"Rs. {item['price']}")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.quick_prompt = None
        st.rerun()


# Main page
st.title("🍽️ Crystal Restaurant")
st.subheader("Your Personal AI Restaurant Assistant")

st.write(
    "Welcome to Crystal Restaurant! "
    "Order delicious food, book your table, "
    "explore our menu or check your previous orders."
)

st.divider()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Get message from quick buttons or chat input
prompt = st.session_state.quick_prompt

if prompt:
    st.session_state.quick_prompt = None
else:
    prompt = st.chat_input("Type your message here...")


# Process message
if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Crystal AI is thinking..."):
            try:
                response = chat_with_agent(
                    st.session_state.messages
                )
                st.markdown(response)

            except Exception as error:
                response = f"Something went wrong: {error}"
                st.error(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
