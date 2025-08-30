import streamlit as st
from streamlit_extras.let_it_rain import rain

# Page setup
st.set_page_config(page_title="A Special Question ❤️", page_icon="💍", layout="centered")

# Custom romantic background
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(120deg, #fceabb, #f8b500, #ffcccc, #d4fc79, #96e6a1);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
}
@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
h1, h2, h3, p {
    text-align: center;
    color: #4a2c2a;
    font-family: "Brush Script MT", cursive;
}
button {
    font-size: 20px !important;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# Main title
st.markdown("## 🌸💫 Hi Cristina Gutierrez Lopez 🌸💫")
st.markdown("### I have something very special to ask you...")

# Step control
if "step" not in st.session_state:
    st.session_state.step = 0

# Step 0: Introduction
if st.session_state.step == 0:
    if st.button("Click here to continue ❤️"):
        st.session_state.step = 1
        st.rerun()

# Step 1: Proposal
elif st.session_state.step == 1:
    st.markdown("## 🌹💍 Cristina Gutierrez Lopez, will you marry me? 💍🌹")
    st.markdown("### You are the sunshine of my life, my forever, my everything 💖")

    rain(emoji="❤️", font_size=40, falling_speed=5, animation_length=10)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes 💖"):
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button("Maybe... 🐢"):
            st.session_state.step = 99
            st.rerun()

# Step 2: Family Question
elif st.session_state.step == 2:
    st.markdown("## 👨‍👩‍👧 Cristina, are you ready to have a family with me for the rest of your life? 💞")
    rain(emoji="🌸", font_size=30, falling_speed=4, animation_length=12)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Yes, forever 💕"):
            st.session_state.step = 3
            st.rerun()
    with col2:
        if st.button("Not sure yet 🌙"):
            st.session_state.step = 98
            st.rerun()

# Step 3: Final Love Confession
elif st.session_state.step == 3:
    st.markdown("## 🌈✨ I love you so much Cristina ✨🌈")
    st.markdown("### You are the best thing that ever happened to me in this life 💕")
    rain(emoji="💖", font_size=35, falling_speed=4, animation_length="infinite")
    rain(emoji="🌹", font_size=30, falling_speed=3, animation_length="infinite")

# Step 98: Unsure response
elif st.session_state.step == 98:
    st.markdown("## 💕 That's okay Cristina 💕")
    st.markdown("### My love for you is endless, and I’ll be here always 🌷✨")
    rain(emoji="🌷", font_size=25, falling_speed=3, animation_length=10)

# Step 99: Maybe response to first question
elif st.session_state.step == 99:
    st.markdown("## 💕 Take your time, Cristina 💕")
    st.markdown("### No matter what, my heart belongs to you 🌹💫 and it always will 🕊️")
    rain(emoji="🌷", font_size=30, falling_speed=3, animation_length=10)
