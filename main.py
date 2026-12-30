import streamlit as st
import re
import json
from support import answer
import chat_history as ch

# =========================
# Emerald Intelligence Theme (CSS)
# =========================
st.markdown("""
<style>
:root {
    --bg: #080B0A;
    --sidebar: #101713;
    --card: #141E18;
    --emerald: #10B981;
    --emerald-bright: #34D399;
    --text: #F0FDF4;
    --text-secondary: #94A3A0;
    --border: #26382E;
}

.stApp {
    background-color: var(--bg);
    color: var(--text);
}

section[data-testid="stSidebar"] {
    background-color: var(--sidebar);
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * {
    color: var(--text);
}

section[data-testid="stSidebar"] button {
    border-radius: 10px;
    border: 1px solid var(--border);
    background: rgba(16, 185, 129, 0.06);
    color: var(--text);
    transition: all 0.18s ease;
    text-align: left;
}
section[data-testid="stSidebar"] button:hover {
    border-color: var(--emerald);
    background: rgba(16, 185, 129, 0.14);
    box-shadow: 0 0 12px rgba(16, 185, 129, 0.18);
}

button[kind="primary"] {
    background: linear-gradient(135deg, var(--emerald), var(--emerald-bright)) !important;
    border: none !important;
    color: #080B0A !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    transition: all 0.18s ease !important;
}
button[kind="primary"]:hover {
    box-shadow: 0 0 18px rgba(16, 185, 129, 0.35) !important;
    transform: translateY(-1px);
}

.ei-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 20px;
    margin-bottom: 16px;
    background: rgba(20, 30, 24, 0.6);
    border: 1px solid var(--border);
    border-radius: 14px;
    backdrop-filter: blur(10px);
}
.ei-brand {
    display: flex;
    align-items: center;
    gap: 12px;
}
.ei-logo {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, var(--emerald), var(--emerald-bright));
    display: flex;
    align-items: center;
    justify-content: center;
    color: #080B0A;
    font-weight: 700;
    font-size: 18px;
    box-shadow: 0 0 14px rgba(16, 185, 129, 0.4);
}
.ei-title {
    font-size: 20px;
    font-weight: 700;
    color: var(--text);
    margin: 0;
}
.ei-subtitle {
    font-size: 12px;
    color: var(--text-secondary);
    margin: 0;
}
.ei-status {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    color: var(--text-secondary);
}
.ei-dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: var(--emerald-bright);
    box-shadow: 0 0 8px var(--emerald-bright);
    animation: ei-pulse 1.6s ease-in-out infinite;
}
@keyframes ei-pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.6; transform: scale(1.15); }
}

[data-testid="stChatMessage"] {
    margin-bottom: 14px;
    animation: ei-fadein 0.25s ease;
}
@keyframes ei-fadein {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
}
[data-testid="stChatMessage"] > div {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.25);
    backdrop-filter: blur(6px);
}

[data-testid="stChatInput"] textarea {
    background: var(--card) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
}
[data-testid="stChatInput"] button {
    background: var(--emerald) !important;
    color: #080B0A !important;
    border-radius: 10px !important;
}

.ei-card {
    background: rgba(20, 30, 24, 0.7);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    margin: 8px 0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.2);
    backdrop-filter: blur(8px);
    transition: border-color 0.18s ease, box-shadow 0.18s ease;
}
.ei-card:hover {
    border-color: var(--emerald);
    box-shadow: 0 0 14px rgba(16, 185, 129, 0.12);
}
.ei-card-title {
    font-size: 13px;
    font-weight: 600;
    color: var(--emerald-bright);
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 6px;
}
.ei-card-body {
    color: var(--text);
    font-size: 14px;
    line-height: 1.5;
}

.ei-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.4px;
}
.ei-badge-high {
    background: rgba(239, 68, 68, 0.15);
    color: #FCA5A5;
    border: 1px solid #EF4444;
}
.ei-badge-medium {
    background: rgba(245, 158, 11, 0.15);
    color: #FCD34D;
    border: 1px solid #F59E0B;
}
.ei-badge-low {
    background: rgba(16, 185, 129, 0.15);
    color: var(--emerald-bright);
    border: 1px solid var(--emerald);
}

.streamlit-expanderHeader {
    color: var(--text) !important;
    font-weight: 600;
}
details {
    background: rgba(20, 30, 24, 0.5);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 6px 10px;
}
details summary {
    color: var(--emerald-bright);
}

.ei-retrieved {
    background: rgba(16, 185, 129, 0.05);
    border-left: 3px solid var(--emerald);
    border-radius: 8px;
    padding: 10px 12px;
    margin: 6px 0;
    font-size: 13px;
    color: var(--text-secondary);
    transition: background 0.18s ease;
}
.ei-retrieved:hover {
    background: rgba(16, 185, 129, 0.1);
}

input, select, textarea {
    background: var(--card) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
label, .stMarkdown, p, span, h1, h2, h3, h4 {
    color: var(--text);
}
.stCaption {
    color: var(--text-secondary) !important;
}

.stSlider [data-baseweb="slider"] div {
    color: var(--emerald);
}

.stSpinner > div {
    border-top-color: var(--emerald) !important;
}

::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: var(--emerald); }

@media (max-width: 768px) {
    .ei-header { flex-direction: column; gap: 10px; align-items: flex-start; }
    .ei-card { padding: 12px; }
}

.ei-hist-item {
    padding: 8px 10px;
    margin: 4px 0;
    border-radius: 8px;
    border: 1px solid transparent;
    font-size: 13px;
    color: var(--text-secondary);
    cursor: pointer;
    transition: all 0.15s ease;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.ei-hist-item:hover {
    background: rgba(16,185,129,0.1);
    border-color: var(--border);
    color: var(--text);
}

/* ===== Orb hero ===== */
.orb-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 40px 0 20px 0;
    text-align: center;
}
.orb-container {
    position: relative;
    width: 220px;
    height: 220px;
    margin: 0 auto 24px auto;
    display: flex;
    align-items: center;
    justify-content: center;
}
.orb-circle {
    width: 200px;
    height: 200px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #6EE7B7 0%, #34D399 18%, #10B981 42%, #065F46 72%, #022C22 100%);
    box-shadow: 0 0 40px rgba(16, 185, 129, 0.55), 0 0 90px rgba(16, 185, 129, 0.3), inset 0 0 30px rgba(255,255,255,0.15);
    animation: orb-breathe 3.2s ease-in-out infinite;
    border: 1px solid rgba(52, 211, 153, 0.25);
    position: relative;
}
.orb-circle::after {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: 50%;
    background: radial-gradient(circle at 30% 30%, rgba(255,255,255,0.35) 0%, transparent 45%);
}
.orb-spark {
    position: absolute;
    width: 4px;
    height: 4px;
    border-radius: 50%;
    background: #A7F3D0;
    box-shadow: 0 0 6px #34D399, 0 0 12px #10B981;
    animation: spark-twinkle 2.4s ease-in-out infinite;
    pointer-events: none;
}
.orb-spark.s1 { top: 8%; left: 18%; animation-delay: 0s; }
.orb-spark.s2 { top: 14%; right: 12%; animation-delay: 0.4s; width: 3px; height: 3px; }
.orb-spark.s3 { bottom: 20%; left: 8%; animation-delay: 0.8s; }
.orb-spark.s4 { bottom: 12%; right: 16%; animation-delay: 1.2s; width: 5px; height: 5px; }
.orb-spark.s5 { top: 42%; left: -6%; animation-delay: 1.6s; width: 3px; height: 3px; }
.orb-spark.s6 { top: 50%; right: -8%; animation-delay: 2.0s; }
@keyframes spark-twinkle {
    0%, 100% { opacity: 0.2; transform: scale(0.6); }
    50% { opacity: 1; transform: scale(1.4); }
}
.orb-glow {
    position: absolute;
    inset: -20px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(16,185,129,0.25) 0%, rgba(16,185,129,0.08) 40%, transparent 70%);
    animation: orb-glow-pulse 3.2s ease-in-out infinite;
    pointer-events: none;
    z-index: -1;
}
@keyframes orb-breathe {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.06); }
}
@keyframes orb-glow-pulse {
    0%, 100% { opacity: 0.7; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.12); }
}
.orb-title {
    font-size: 30px;
    font-weight: 700;
    color: var(--text);
    margin: 6px 0 4px 0;
    letter-spacing: 0.5px;
}
.orb-tagline {
    font-size: 15px;
    color: var(--text-secondary);
    margin: 0 0 10px 0;
}
.orb-status {
    font-size: 13px;
    color: var(--emerald-bright);
    margin: 0;
}
.orb-welcome {
    max-width: 520px;
    margin: 18px auto 0 auto;
    color: var(--text-secondary);
    font-size: 14px;
    line-height: 1.6;
}

.ei-sidebar-logo {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 14px;
}
.ei-sidebar-logo .mark {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: linear-gradient(135deg, var(--emerald), var(--emerald-bright));
    display: flex;
    align-items: center;
    justify-content: center;
    color: #080B0A;
    font-weight: 700;
    font-size: 17px;
    box-shadow: 0 0 14px rgba(16, 185, 129, 0.4);
}
.ei-sidebar-logo .name {
    font-weight: 700;
    font-size: 17px;
    color: var(--text);
}
.ei-sidebar-logo .sub {
    font-size: 11px;
    color: var(--text-secondary);
}
.ei-section-label {
    font-size: 11px;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin: 10px 0 4px 0;
}
</style>
""", unsafe_allow_html=True)

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="TweetAssist AI",
    layout="wide"
)

# =========================
# Session state
# =========================
if "active_conv_id" not in st.session_state:
    st.session_state.active_conv_id = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "quick_prompt" not in st.session_state:
    st.session_state.quick_prompt = None
if "confirm_clear" not in st.session_state:
    st.session_state.confirm_clear = False
if "search_query" not in st.session_state:
    st.session_state.search_query = ""

# =========================
# Helper: parse AI response
# =========================
def parse_response(text):
    def grab(label, nxt):
        pat = rf"\*\*{label}\*\*\s*(.*?)(?=\*\*{nxt}\*\*|\Z)" if nxt else rf"\*\*{label}\*\*\s*(.*)"
        m = re.search(pat, text, re.S)
        return m.group(1).strip() if m else ""
    issue = grab("Issue Summary", "Urgency Level")
    urgency = grab("Urgency Level", "Suggested Reply")
    reply = grab("Suggested Reply", None)
    if not (issue or urgency or reply):
        reply = text
    return issue, urgency, reply


def urgency_badge_html(level):
    lvl = level.lower()
    if "high" in lvl:
        return '<span class="ei-badge ei-badge-high">HIGH URGENCY</span>'
    if "medium" in lvl:
        return '<span class="ei-badge ei-badge-medium">MEDIUM URGENCY</span>'
    if "low" in lvl:
        return '<span class="ei-badge ei-badge-low">LOW URGENCY</span>'
    return '<span class="ei-badge ei-badge-low">' + level.upper() + '</span>'


def load_conversation(cid):
    st.session_state.active_conv_id = cid
    st.session_state.messages = ch.get_messages(cid) if cid else []


def start_new_chat():
    st.session_state.active_conv_id = None
    st.session_state.messages = []


# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.markdown("""
    <div class="ei-sidebar-logo">
        <div class="mark">T</div>
        <div>
            <div class="name">TweetAssist AI</div>
            <div class="sub">Emerald Intelligence</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("New Chat", use_container_width=True, type="primary"):
        start_new_chat()
        st.rerun()

    # Search
    sq = st.text_input("Search chat history", value=st.session_state.search_query,
                        placeholder="Search conversations...", label_visibility="collapsed")
    st.session_state.search_query = sq

    st.divider()

    # Conversation list grouped by date
    convs = ch.search_conversations(st.session_state.search_query)
    groups = ch.group_by_date(convs)
    order = ["Today", "Yesterday", "Previous 7 Days", "Older"]
    any_shown = False
    for gname in order:
        items = groups.get(gname, [])
        if not items:
            continue
        st.markdown(f'<div class="ei-section-label">{gname}</div>', unsafe_allow_html=True)
        for cv in items:
            any_shown = True
            c1, c2 = st.columns([5, 1])
            with c1:
                title = cv["title"] or "Untitled"
                if st.button(title, key=f"conv_{cv['id']}", use_container_width=True):
                    load_conversation(cv["id"])
                    st.rerun()
            with c2:
                if st.button("×", key=f"del_{cv['id']}"):
                    ch.delete_conversation(cv["id"])
                    if st.session_state.active_conv_id == cv["id"]:
                        start_new_chat()
                    st.rerun()
    if not any_shown:
        st.caption("No conversations yet.")

    st.divider()

    # Retrieval settings
    st.header("Retrieval Settings")
    st.markdown("Model status: Online")
    top_k = st.slider(
        "Number of similar complaints",
        min_value=2,
        max_value=10,
        value=4,
        step=1
    )
    st.caption("Higher values = broader context but slower responses.")
    st.divider()
    urgency_filter = st.selectbox(
        "Urgency focus",
        ["All", "High priority", "Medium and High", "Low only"]
    )
    st.divider()
    st.subheader("Quick tests")
    st.caption("Run common customer complaint scenarios instantly.")
    if st.button("Delayed delivery", use_container_width=True):
        st.session_state.quick_prompt = (
            "My order was supposed to arrive last week and I still haven't received it."
        )
        st.rerun()
    if st.button("Refund issue", use_container_width=True):
        st.session_state.quick_prompt = (
            "I returned the item two weeks ago and still haven't received my refund."
        )
        st.rerun()
    if st.button("Login problem", use_container_width=True):
        st.session_state.quick_prompt = (
            "I can't log into my account and the password reset isn't working."
        )
        st.rerun()
    st.divider()

    # Clear all with confirmation
    if not st.session_state.confirm_clear:
        if st.button("Clear all conversations", use_container_width=True):
            st.session_state.confirm_clear = True
            st.rerun()
    else:
        st.warning("Delete all conversations? This cannot be undone.")
        cc1, cc2 = st.columns(2)
        with cc1:
            if st.button("Yes, delete all", use_container_width=True, type="primary"):
                ch.clear_all()
                start_new_chat()
                st.session_state.confirm_clear = False
                st.rerun()
        with cc2:
            if st.button("Cancel", use_container_width=True):
                st.session_state.confirm_clear = False
                st.rerun()

# =========================
# Main header
# =========================
st.markdown("""
<div class="ei-header">
    <div class="ei-brand">
        <div class="ei-logo">T</div>
        <div>
            <p class="ei-title">TweetAssist AI</p>
            <p class="ei-subtitle">Customer Support Intelligence Platform</p>
        </div>
    </div>
    <div class="ei-status">
        <span class="ei-dot"></span>
        <span>Online</span>
    </div>
</div>
""", unsafe_allow_html=True)

# =========================
# Main content: orb hero OR chat
# =========================
active_id = st.session_state.active_conv_id

if active_id is None:
    # Orb hero
    st.markdown("""
    <div class="orb-wrap">
        <div class="orb-container">
            <div class="orb-glow"></div>
            <div class="orb-circle"></div>
            <span class="orb-spark s1"></span>
            <span class="orb-spark s2"></span>
            <span class="orb-spark s3"></span>
            <span class="orb-spark s4"></span>
            <span class="orb-spark s5"></span>
            <span class="orb-spark s6"></span>
        </div>
        <div class="orb-title">TweetAssist AI</div>
        <div class="orb-tagline">Your Intelligent Customer Support Assistant</div>
        <div class="orb-status">Ready to analyse customer complaints</div>
        <div class="orb-welcome">
            Describe a customer complaint below and TweetAssist AI will analyse the issue,
            classify urgency, and draft a suggested reply using your support knowledge base.
        </div>
    </div>
    """, unsafe_allow_html=True)
else:
    # Chat view
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            if message["role"] == "assistant" and isinstance(message.get("parsed"), dict):
                p = message["parsed"]
                if p.get("issue"):
                    st.markdown(f'<div class="ei-card"><div class="ei-card-title">Issue Summary</div><div class="ei-card-body">{p["issue"]}</div></div>', unsafe_allow_html=True)
                if p.get("urgency"):
                    st.markdown(f'<div class="ei-card"><div class="ei-card-title">Urgency Level</div>{urgency_badge_html(p["urgency"])}<div class="ei-card-body" style="margin-top:6px;">{p["urgency"]}</div></div>', unsafe_allow_html=True)
                if p.get("reply"):
                    st.markdown('<div class="ei-card"><div class="ei-card-title">Suggested Reply</div></div>', unsafe_allow_html=True)
                    st.code(p["reply"], language=None)
                if message.get("retrieved"):
                    with st.expander("Retrieved similar complaints"):
                        for d in message["retrieved"]:
                            st.markdown(f'<div class="ei-retrieved">{d}</div>', unsafe_allow_html=True)
            else:
                st.markdown(message["content"])

# =========================
# User input
# =========================
user_input = st.chat_input("Describe the customer's complaint...")

if st.session_state.quick_prompt:
    question = st.session_state.quick_prompt
    st.session_state.quick_prompt = None
elif user_input:
    question = user_input
else:
    question = None

if question:
    # Ensure active conversation
    if st.session_state.active_conv_id is None:
        title = ch.make_title(question)
        cid = ch.create_conversation(title)
        st.session_state.active_conv_id = cid
        st.session_state.messages = []

    cid = st.session_state.active_conv_id

    # user message
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.messages.append({"role": "user", "content": question})
    ch.add_message(cid, "user", question)

    # assistant response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing support signals..."):
            response, docs = answer(question, top_k)
            issue, urgency, reply = parse_response(response)
            retrieved = []
            if docs:
                for d in docs:
                    retrieved.append(str(d.page_content[:300]))

            if issue:
                st.markdown(f'<div class="ei-card"><div class="ei-card-title">Issue Summary</div><div class="ei-card-body">{issue}</div></div>', unsafe_allow_html=True)
            if urgency:
                st.markdown(f'<div class="ei-card"><div class="ei-card-title">Urgency Level</div>{urgency_badge_html(urgency)}<div class="ei-card-body" style="margin-top:6px;">{urgency}</div></div>', unsafe_allow_html=True)
            if reply:
                st.markdown('<div class="ei-card"><div class="ei-card-title">Suggested Reply</div></div>', unsafe_allow_html=True)
                st.code(reply, language=None)

            with st.expander("Retrieved similar complaints"):
                if retrieved:
                    for r in retrieved:
                        st.markdown(f'<div class="ei-retrieved">{r}</div>', unsafe_allow_html=True)
                else:
                    st.caption("No similar complaints found.")

    parsed = {"issue": issue, "urgency": urgency, "reply": reply}
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "parsed": parsed,
        "retrieved": retrieved,
    })
    ch.add_message(cid, "assistant", response, parsed=parsed, retrieved=retrieved)
    st.rerun()
