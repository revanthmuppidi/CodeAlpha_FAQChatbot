import streamlit as st

def header(title, subtitle, start, end):
    st.set_page_config(page_title=title, layout="centered")
    st.markdown(f"""<style>
    .hero {{background:linear-gradient(120deg,{start},{end});color:#fff;padding:2rem;
           border-radius:20px 20px 20px 4px;margin-bottom:1.5rem}}
    .hero h1 {{color:#fff;margin:0;padding:0;font-size:2.1rem}}
    .hero p {{margin:.6rem 0 0;font-size:1.05rem}}
    .stButton button {{background:{start};color:#fff;border:0;border-radius:10px;
           width:100%;padding:.6rem;font-weight:600}}
    .stButton button:hover {{filter:brightness(1.15);color:#fff}}
    </style><div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>""",
    unsafe_allow_html=True)
