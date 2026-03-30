import streamlit as st
from textblob import TextBlob

# Set the page configuration for the browser tab
st.set_page_config(page_title="Sentiment Analyzer", layout="centered")

# Main title and description
st.title("Text Sentiment Analyzer SaaS")
st.write("Enter text below to automatically detect if the tone is Positive, Negative, or Neutral.")

# Create a text input box for the user
user_input = st.text_area("Enter text here:", height=150)

# Create an execution button
if st.button("Analyze Sentiment"):
    # Ensure the user actually entered text
    if user_input.strip():
        
        # Process the text using TextBlob
        blob = TextBlob(user_input)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity

        # Categorize the sentiment based on polarity
        if polarity > 0.1:
            sentiment_label = "Positive"
        elif polarity < -0.1:
            sentiment_label = "Negative"
        else:
            sentiment_label = "Neutral"

        # Display the results section
        st.divider()
        st.subheader("Analysis Results")
        st.markdown(f"**Overall Sentiment:** {sentiment_label}")
        
        # Display the exact metrics using Streamlit's metric component
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                label="Polarity Score", 
                value=round(polarity, 2), 
                help="-1.0 (Very Negative) to 1.0 (Very Positive)"
            )
        with col2:
            st.metric(
                label="Subjectivity Score", 
                value=round(subjectivity, 2), 
                help="0.0 (Pure Fact) to 1.0 (Pure Opinion)"
            )
    else:
        # Show a warning if the text box is empty
        st.warning("Please enter some text to analyze.")
