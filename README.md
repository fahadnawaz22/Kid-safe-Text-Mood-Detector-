# Kid-safe Text-Mood Detector

A simple web app built with Streamlit and TextBlob that detects the mood of a short sentence and returns a kid-friendly emoji with a one-line explanation. Suitable for students aged 12–16.

## Setup and Run Instructions

1. Ensure you have Python 3.9+ installed.
2. Clone or download this repository.
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `streamlit run app.py`
5. Open the provided local URL in your browser.

## What the Project Does and How Kids Learn from It

This app introduces kids to text classification and sentiment analysis. By entering sentences, they see how words can convey emotions, learning about positive, negative, and neutral sentiments. It promotes safe online communication by filtering inappropriate content.

## How You’d Teach It in 60 Minutes

1. **Introduction (10 min):** Explain emotions in text and show examples.
2. **Demo (10 min):** Run the app and input sentences.
3. **Hands-on (20 min):** Kids modify sentences and observe changes.
4. **Teacher Mode (10 min):** Discuss how TextBlob works.
5. **Wrap-up (10 min):** Discuss real-world applications and safety.

## Known Limitations

- Uses simple sentiment analysis; may not catch nuanced emotions.
- Bad word list is basic; expand for better safety.
- No heavy models, so accuracy is limited.
