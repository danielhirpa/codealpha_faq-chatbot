import streamlit as st
from bot_engine import FAQChatbot

st.set_page_config(page_title="FAQ Chatbot", page_icon="💬")
st.title("💬 FAQ Assistant")
st.caption("Ask a question or click a sample prompt to test matching.")


@st.cache_resource
def load_bot():
    return FAQChatbot("faqs.json")


bot = load_bot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi there! How can I help you today?"}
    ]

st.markdown("**Sample test queries:**")
cols = st.columns(3)
sample_queries = [
    "forgot my login password",
    "can i try pro for free?",
    "export files as csv",
]
selected_prompt = None
for col, sample in zip(cols, sample_queries):
    if col.button(sample, use_container_width=True):
        selected_prompt = sample

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Type your question here...") or selected_prompt

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    answer, score, intent = bot.get_response(prompt)
    response_text = f"{answer}\n\n*(Intent: `{intent}` | Confidence: {score:.2f})*"

    st.session_state.messages.append({"role": "assistant", "content": response_text})
    with st.chat_message("assistant"):
        st.markdown(response_text)