import streamlit as st
import ollama

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- Custom CSS ----------------
st.markdown("""
<style>

.stApp{
    background:#0f172a;
    color:white;
}

h1{
    color:#38bdf8;
}

section[data-testid="stSidebar"]{
    background:#111827;
}

.stChatMessage{
    border-radius:15px;
    padding:10px;
    margin-bottom:10px;
}

.stButton>button{
    width:100%;
    border-radius:10px;
    background:#2563eb;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ----------------
with st.sidebar:

    st.title("🤖 AI Chatbot")

    st.write("Powered by Ollama")

    model = st.selectbox(
        "Choose Model",
        [
            "llama3.2",
            "mistral",
            "gemma3"
        ]
    )

    if st.button("🗑 Clear Chat"):
        st.session_state.messages=[]
        st.rerun()

# ---------------- Title ----------------
st.title("🤖 AI Chatbot")
st.caption("Powered by Streamlit + Ollama")

# ---------------- Chat History ----------------
if "messages" not in st.session_state:
    st.session_state.messages=[]

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- Chat Input ----------------
prompt=st.chat_input("Ask Anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        placeholder=st.empty()

        full_response=""

        try:

            stream=ollama.chat(

                model=model,

                messages=st.session_state.messages,

                stream=True

            )

            for chunk in stream:

                if "message" in chunk:

                    full_response += chunk["message"]["content"]

                    placeholder.markdown(full_response+"▌")

            placeholder.markdown(full_response)

        except Exception as e:

            full_response=f"❌ Error: {e}"

            placeholder.error(full_response)

    st.session_state.messages.append(

        {

            "role":"assistant",

            "content":full_response

        }

    )