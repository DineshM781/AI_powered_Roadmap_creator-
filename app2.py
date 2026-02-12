import streamlit as st
from google import genai
import os


st.set_page_config(page_title="StepAhead: AI Roadmap Generator", page_icon="🗺️")

if "GEMINI_API_KEY" in st.secrets:
    API_KEY = st.secrets["GEMINI_API_KEY"]
else:
    st.error("❌ API Key not found. Please add GEMINI_API_KEY to your secrets.toml.")
    st.stop()


client = genai.Client(api_key=API_KEY)

def generate_roadmap(topic):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Generate a professional learning roadmap for: {topic}. Include core concepts, projects, and resources."
        )
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg:
            return "⚠️ Quota Exhausted: You've hit your daily free limit. Please try again tomorrow or upgrade your plan."
        if "404" in error_msg:
            return "⚠️ Model Not Found: This model version has been retired. Updating to Gemini 2.5..."
        return f"⚠️ Error: {error_msg}"

st.title("🗺️ AI Roadmap Generator")
st.write("Powered by Gemini 2.5 Flash")

user_topic = st.text_input("🎯 Enter a topic you want to master:", placeholder="e.g. Python for Data Science")

if st.button("🚀 Generate Roadmap"):
    if not user_topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Analyzing the best path for you..."):
            result = generate_roadmap(user_topic)
            st.markdown(result)