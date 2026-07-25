import streamlit as st
#import pandas as pd
#import joblib
import os


# 1. Force download/verify the model BEFORE importing utils
try:
    import en_core_web_sm
) except ImportError:
    os.system("python -m spacy download en_core_web_sm")

# 2. Now it is safe to import your utilities
from utils import preprocessor
import pandas as pd
import joblib

def run():
    model = joblib.load('model.joblib')


from utils import preprocessor

def run():
    model = joblib.load('model.joblib')

    st.title("Sentiment Analysis")
    st.text("Basic app to detect the sentiment of text.")
    st.text("")
    userinput = st.text_input('Enter text below, then click the Predict button.', placeholder='Input text HERE')
    st.text("")
    # Custom CSS to style the Streamlit button
    st.markdown("""
    <style>
    div.stButton > button {
        background-color: #4CAF50; /* Green background */
        color: white;             /* White text color */
        border-radius: 8px;       /* Rounded corners */
        border: none;             /* Remove border */
        padding: 10px 24px;       /* Add padding */
        font-weight: bold;        /* Bold text */
        transition: 0.3s;         /* Smooth hover effect */
    }
    /* Change background color when hovering over the button */
    div.stButton > button:hover {
        background-color: #45a049; /* Darker green on hover */
        color: white;
        border: none;
    }
    /* Keep button styling active when clicked */
    div.stButton > button:active {
        background-color: #3e8e41;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)
    predicted_sentiment = ""
    if st.button("Predict"):
        predicted_sentiment = model.predict(pd.Series([userinput]))[0]
        if predicted_sentiment == 1:
            output = 'positive 👍'
        else:
            output = 'negative 👎'
        sentiment=f'Predicted sentiment of "{userinput}" is {output}.'
        st.success(sentiment)

if __name__ == "__main__":
    run()
