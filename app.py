import streamlit as st
from chatbot import FAQBot

st.set_page_config(page_title="CodeAlpha FAQ Chatbot", page_icon="🤖")


@st.cache_resource
def load_bot():
    return FAQBot("faqs.json")


bot = load_bot()

st.title("🤖 CodeAlpha Internship FAQ Bot")
st.caption("Ask anything about the CodeAlpha AI internship: tasks, perks, submission, certificates.")

with st.sidebar:
    st.header("Try asking")
    samples = ["What perks do interns get?", "How many tasks must I complete?",
               "How do I name my GitHub repo?", "How do I submit my task?",
               "How can I contact CodeAlpha?"]
    for s in samples:
        if st.button(s, use_container_width=True):
            st.session_state["pending"] = s
    show_debug = st.checkbox("Show match details")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant",
                                  "content": "Hi! 👋 I can answer questions about the CodeAlpha AI internship. What would you like to know?"}]

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_input = st.chat_input("Type your question...") or st.session_state.pop("pending", None)

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    result = bot.ask(user_input)
    if result["answer"]:
        reply = result["answer"]
        if show_debug:
            reply += f"\n\n*Matched: “{result['matched']}” (similarity {result['score']:.2f})*"
    else:
        reply = "Sorry, I couldn't find a good answer. Did you mean one of these?\n\n" + \
                "\n".join(f"- {q}" for q in result["suggestions"])
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
