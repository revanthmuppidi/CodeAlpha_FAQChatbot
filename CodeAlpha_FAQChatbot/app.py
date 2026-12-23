from datetime import datetime
from html import escape
import streamlit as st
from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity
from faqs import FAQS

st.set_page_config(page_title="PayEasy Help", layout="centered")
st.markdown("""<style>
.stApp {color:#f5f3ff;background-color:#0f0a1f;background-attachment:fixed;
  background-image:
    radial-gradient(rgba(255,255,255,.07) 1px, transparent 1px),
    radial-gradient(circle at 10% 15%, rgba(124,58,237,.55), transparent 40%),
    radial-gradient(circle at 90% 30%, rgba(219,39,119,.35), transparent 40%),
    radial-gradient(circle at 50% 100%, rgba(14,165,233,.35), transparent 50%);
  background-size:22px 22px, 100% 100%, 100% 100%, 100% 100%}
[data-testid="stVerticalBlockBorderWrapper"] {background:rgba(20,15,35,.6);border-radius:18px}
[data-testid="stBottom"] > div {background:transparent}
header[data-testid="stHeader"] {background:transparent}
.block-container {max-width:520px}
.top {background:#5b21b6;border-radius:18px;padding:14px 18px;display:flex;gap:12px;
      align-items:center;margin-bottom:14px;color:#fff}
.logo {width:44px;height:44px;border-radius:50%;background:#fff;color:#5b21b6;
       display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px}
.row {display:flex;margin:8px 0}
.row.user {justify-content:flex-end}
.bubble {max-width:80%;padding:10px 14px;border-radius:18px 18px 18px 4px;
         background:#2a2142;color:#f5f3ff}
.user .bubble {background:#7c3aed;border-radius:18px 18px 4px 18px}
.time {font-size:11px;opacity:.7;text-align:right;margin-top:3px}
.stButton button {background:#1f1835;color:#e9d5ff;border:1px solid #7c3aed;
       border-radius:30px;width:100%}
.stButton button:hover {background:#7c3aed;color:#fff}
</style>
<div class="top"><div class="logo">₹</div>
<div><b>PayEasy Help</b><br><small>Automated assistant</small></div></div>""",
            unsafe_allow_html=True)

stemmer = PorterStemmer()

def clean(text):
    words = wordpunct_tokenize(text.lower())
    return [stemmer.stem(w) for w in words if w.isalnum() and w not in ENGLISH_STOP_WORDS]

questions = [q for _, asks, _ in FAQS for q in asks]
answers = [a for _, asks, a in FAQS for _ in asks]
vectorizer = TfidfVectorizer(analyzer=clean)
matrix = vectorizer.fit_transform(questions)

def reply(query):
    if query.lower().strip(" !.") in ("hi", "hello", "hey"):
        return "Hello! Ask me about payments, refunds, your UPI PIN or bank accounts."
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    best = scores.argmax()
    if scores[best] < 0.3:
        return "Sorry, I don't know that yet. Try one of the buttons below."
    return answers[best]

def message(role, text):
    return (role, text, datetime.now().strftime("%I:%M %p"))

if "chat" not in st.session_state:
    st.session_state.chat = [message("bot", "Hi! How can I help you today?")]

chat_area = st.container(height=420)
picked = None
columns = st.columns(3)
for i, (label, asks, _) in enumerate(FAQS[:6]):
    if columns[i % 3].button(label):
        picked = asks[0]

query = st.chat_input("Type your question") or picked
if query:
    st.session_state.chat += [message("user", query), message("bot", reply(query))]

with chat_area:
    for role, text, time in st.session_state.chat:
        st.markdown(f'<div class="row {role}"><div class="bubble">{escape(text)}'
                    f'<div class="time">{time}</div></div></div>', unsafe_allow_html=True)
