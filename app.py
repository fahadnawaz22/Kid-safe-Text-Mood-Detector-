import streamlit as st
from textblob import TextBlob

# List of bad words to filter (simple list, can be expanded)
BAD_WORDS = ["badword1", "badword2", "inappropriate"]  # Replace with actual bad words if needed

def detect_mood(text):
    # Check for bad words
    if any(word in text.lower() for word in BAD_WORDS):
        return "😐", "Please keep it appropriate!"

    # Analyze sentiment using TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        return "😀", "Sounds happy!"
    elif polarity < -0.1:
        return "😞", "Sounds sad!"
    else:
        return "😐", "Sounds neutral!"

st.title("Kid-safe Text-Mood Detector")

st.write("Hi there, please leave a text and I will analyze your current mood")

with st.form(key='mood_form'):
    # Input box
    user_input = st.text_input("Enter a short sentence:", placeholder="Ex: I'm very happy today")

    # Button aligned to the right below the input
    col1, col2 = st.columns([3, 1])
    with col2:
        generate_button = st.form_submit_button("Generate Mood")

    if generate_button and user_input:
        emoji, explanation = detect_mood(user_input)
        st.markdown(f"<div style='text-align: center; font-size: 48px;'>{emoji}</div>", unsafe_allow_html=True)
        st.markdown(f"<div style='text-align: center;'>{explanation}</div>", unsafe_allow_html=True)

# Teacher Mode
if st.checkbox("Teacher Mode"):
    st.subheader("How the App Works")
    st.write("""
    This app uses TextBlob to analyze the sentiment (mood) of your text.
    - Positive words → Happy 😀
    - Negative words → Sad 😞
    - Neutral or unknown → Neutral 😐
    - Bad words are filtered for safety.
    """)
