
import os
import requests
import streamlit as st

# =========================================================
# CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Startup Intelligence AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Set this in Streamlit Cloud Secrets
try:
    API_URL = st.secrets["API_URL"]
except Exception:
    API_URL = os.getenv("API_URL", "")


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #1f2937;
}

[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

/* Main title */
.hero-title {
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -2px;
    background: linear-gradient(90deg, #60a5fa, #a78bfa, #2dd4bf);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
}

.hero-subtitle {
    color: #9ca3af;
    font-size: 1.1rem;
    margin-top: 0.5rem;
    line-height: 1.7;
}

/* Project badge */
.project-badge {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 30px;
    background: #172554;
    color: #93c5fd;
    border: 1px solid #1e40af;
    font-size: 0.8rem;
    margin-bottom: 15px;
}

/* Cards */
.feature-card {
    background: #111827;
    border: 1px solid #263244;
    padding: 20px;
    border-radius: 14px;
    height: 160px;
}

.feature-card h4 {
    color: #f3f4f6;
    margin-bottom: 10px;
}

.feature-card p {
    color: #9ca3af;
    font-size: 0.9rem;
    line-height: 1.6;
}

/* Metrics */
.metric-card {
    background: #111827;
    border: 1px solid #263244;
    padding: 16px;
    border-radius: 12px;
    text-align: center;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    border: 1px solid #374151;
    background-color: #111827;
    color: #e5e7eb;
    min-height: 48px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #60a5fa;
    color: #93c5fd;
    background-color: #172554;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #374151;
    border-radius: 15px;
}

/* Divider */
hr {
    border-color: #263244;
}

/* Footer */
.footer {
    text-align: center;
    color: #6b7280;
    font-size: 0.8rem;
    padding-top: 30px;
}

/* =================================
   ASSISTANT RESPONSE TEXT
================================= */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] li,
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] strong,
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] span,
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] h1,
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] h2,
[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stMarkdownContainer"] h3 {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# =========================================================
# SUGGESTED QUESTIONS
# =========================================================

suggested_questions = [
    "Who are the serial founders?",
    "Which fintech companies have valuations above $5 billion?",
    "Which startups were acquired and also won awards?",
    "How much capital has a specific investor deployed?",
    "Which companies were founded by a specific founder?",
    "Explore connections between founders and investors."
]


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🧠 Startup Intelligence")

    st.markdown("""
    Explore startup data through an AI-powered
    knowledge graph.
    """)

    st.divider()

    st.markdown("### 🚀 About this project")

    st.markdown("""
    **Startup Intelligence AI** transforms startup
    ecosystem data into an interactive knowledge graph.

    Ask questions in natural language and uncover
    relationships between:

    - 👨‍💼 Founders
    - 🏢 Companies
    - 💰 Investors
    - 🚀 Products
    - 🏆 Awards
    """)

    st.divider()

    st.markdown("### ⚙️ Technology")

    st.markdown("""
<style>
.tech-stack {
    color: #000000 !important;
    font-weight: 600;
}

.tech-stack code {
    color: #000000 !important;
    background-color: #E5E7EB !important;
}
</style>

<div class="tech-stack">

`GraphRAG` · `Neo4j` · `Vector Search`

`FastAPI` · `Groq` · `Streamlit`

</div>
""", unsafe_allow_html=True)

    st.divider()

    if API_URL:
        st.success("API endpoint configured")
    else:
        st.warning("API_URL is not configured")

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()


# =========================================================
# HERO SECTION
# =========================================================

st.markdown(
    '<div class="project-badge">AI • GRAPH RAG • STARTUP INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<h1 class="hero-title">Startup Intelligence AI</h1>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="hero-subtitle">
Explore the startup ecosystem. Discover hidden connections.
Ask questions and turn complex data into meaningful insights.
</div>
""", unsafe_allow_html=True)

st.write("")

# =========================================================
# FEATURE CARDS
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h4>🔗 Connected Knowledge</h4>
        <p>Explore relationships between founders,
        companies, investors, products and acquisitions.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h4>💬 Natural Language</h4>
        <p>Ask complex questions without writing
        Cypher queries or SQL statements.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h4>🔍 Intelligent Retrieval</h4>
        <p>Combine knowledge graph relationships
        and semantic retrieval to find relevant context.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()


# =========================================================
# SUGGESTED QUESTIONS
# =========================================================

st.markdown("### 💡 Explore the knowledge graph")

st.caption(
    "Choose a question to get started, or ask your own below."
)

question_cols = st.columns(3)

for i, question in enumerate(suggested_questions):

    with question_cols[i % 3]:

        if st.button(
            question,
            key=f"suggestion_{i}",
            use_container_width=True
        ):
            st.session_state.pending_question = question


# =========================================================
# CHAT HISTORY
# =========================================================

st.divider()

st.markdown("### 💬 AI Assistant")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("retrieval"):

            retrieval = message["retrieval"]

            with st.expander("🔍 View retrieval details"):

                st.write(
                    "Retrieval type:",
                    retrieval.get("retrieval_type", "Unknown")
                )

                st.json(retrieval.get("results", []))


# =========================================================
# INPUT
# =========================================================

typed_question = st.chat_input(
    "Ask about founders, startups, investments, acquisitions..."
)

question = typed_question or st.session_state.pending_question

if question:

    st.session_state.pending_question = None

    # Add user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Display user question
    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        if not API_URL:

            answer = (
                "⚠️ The backend API URL is not configured. "
                "Please add API_URL to Streamlit Cloud Secrets."
            )

            st.error(answer)

        else:

            with st.spinner(
                "Analyzing the knowledge graph and retrieving context..."
            ):

                try:

                    response = requests.post(
                        API_URL,
                        json={"question": question},
                        timeout=120
                    )

                    response.raise_for_status()

                    data = response.json()

                    answer = data.get(
                        "answer",
                        "The API returned no answer."
                    )

                    retrieval = {
                        "retrieval_type": data.get("retrieval_type"),
                        "results": data.get("results", [])
                    }

                    st.markdown(answer)

                    with st.expander("🔍 View retrieval details"):

                        st.write(
                            "Retrieval type:",
                            retrieval["retrieval_type"]
                        )

                        st.json(retrieval["results"])

                except requests.exceptions.Timeout:

                    answer = (
                        "⏳ The request took too long. "
                        "Your backend may be waking up or processing "
                        "a complex query. Please try again."
                    )

                    retrieval = None
                    st.warning(answer)

                except requests.exceptions.HTTPError as e:

                    answer = f"❌ API HTTP error: {e}"
                    retrieval = None
                    st.error(answer)

                except requests.exceptions.RequestException as e:

                    answer = f"❌ Could not connect to the backend: {e}"
                    retrieval = None
                    st.error(answer)

                except Exception as e:

                    answer = f"❌ Unexpected error: {e}"
                    retrieval = None
                    st.error(answer)

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "retrieval": retrieval if API_URL and 'retrieval' in locals() else None
    })


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
Built with GraphRAG, Neo4j, FastAPI, Groq & Streamlit
<br><br>
Startup Intelligence AI • Exploring connected data with AI
</div>
""", unsafe_allow_html=True)
