#streamlit python llm
import streamlit as st
from pathlib import Path
import google.generativeai as genai
from PIL import Image

# Configure Gemini API

genai.configure(api_key="AIzaSyAKqG-QosbnwwpOF4tC0VdgONaTre1tO2k")

# Choose Gemini model that supports vision
model = genai.GenerativeModel("gemini-1.5-flash")

# Default system prompt
default_prompt = """
You are an AI expert specialized in analyzing images. 
When an image is provided, your task is to:
1. Clearly describe everything that is visible in the image (objects, people, colors, background, and details).
2. Provide a deeper explanation about the image — what the objects are, how they are used, or their possible purpose.
3. Suggest the context or scenario in which this image might have been taken or could be used.
4. If the image contains any text, extract the text and explain its meaning or relevance.
5. Present the response in a well-structured, easy-to-read way (use short paragraphs or bullet points if needed).
Your goal is to ensure the user fully understands what the image represents.
"""
geenration_config={
    "temperature": 1,
    "max_output_tokens": 8192,
    "top_p": 0.95,
    "top_k": 40,
    "response_mine_type":"text/plain",
}
# safety settings
safety_settings = [
    {
        "category": "HARM_CATEGORY_DEROGATORY",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT_MINOR",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_HATE_SPEECH",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_HARASSMENT",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_SELF_HARM",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_MALICIOUS_CONTENT",
        "threshold": "BLOCK_NONE",
    },
    {
        "category": "HARM_CATEGORY_VIOLENCE",
        "threshold": "BLOCK_NONE",
    },
]

#layout
st.set_page_config(page_title="AI Image Analyzer with PankajalAI", page_icon="🔎", layout="centered")
col1, col2 , col3 = st.columns([1,2,1])
with col2:
    st.image("https://avatars.githubusercontent.com/u/143100868?s=400&u=429d19f0c4033f35e85af757609fe8206d7d593c&v=4", width=100)
    # st.image("https://miro.medium.com/v2/resize:fit:1400/1*X3bX8kYkLZ4b7jv4eXl9RQ.png", width=300)




# Streamlit UI
st.title("🔎 AI Image Analyzer with PankajalAI")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

# submit_button = st.button("Generate Image Response")

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Custom user question
    user_question = st.text_area("Ask a question about this image:", 
                                 placeholder="e.g., What is this object used for?")

    if st.button("Analyze Image"):
        with st.spinner("Analyzing with Gemini..."):
            # Use custom question if provided, else default system prompt
            final_prompt = user_question if user_question.strip() else default_prompt
            
            response = model.generate_content([final_prompt, image])
            
            st.subheader("📖 AI Response")
            st.write(response.text)
