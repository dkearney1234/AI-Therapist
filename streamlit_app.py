#!/usr/bin/env python3
import streamlit as st

st.set_page_config(page_title="Online Instant AI Therapist", page_icon="🛋️", layout="centered")

st.markdown(
    """
    <style>
    .hero {
        padding: 2rem 1.5rem;
        border-radius: 20px;
        border: 1px solid rgba(120,120,120,0.2);
        text-align: center;
        margin-bottom: 1.25rem;
    }
    .reply {
        padding: 1rem 1.1rem;
        border-radius: 16px;
        border: 1px solid rgba(120,120,120,0.18);
        margin-top: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1 style="margin-bottom:0.35rem;">Online Instant AI Therapist</h1>
        <div style="opacity:0.8;">Emotionally available in under 3 seconds.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

name = st.text_input("What’s your name?")

if name:
    st.write(f"Hi {name} — what did you want to talk about today? What seems to be bothering you?")
    issue = st.text_area("Tell me everything")

    if st.button("Get instant analysis", type="primary"):
        if name.strip().lower() == "mike":
            reply = f"Well {name}, have you tried drinking 3-5 Guiness?"
        else:
            reply = (
                f"Well {name}, it sounds like you're gay and retarded"
            )

        st.markdown(
            f"""
            <div class="reply">
                {reply}
            </div>
            """,
            unsafe_allow_html=True,
        )