# if you dont use pipenv uncomment the following:
# from dotenv import load_dotenv
# load_dotenv()


#Step1: Setup UI with streamlit (model provider, model, system prompt, web_search, query)
import streamlit as st
import requests

st.set_page_config(page_title="Health AI Chatbot", layout="centered")
st.title("Health AI Chatbot Assistant")
st.write("Enter health details and ask your question!")

# Health form inputs
st.subheader("Patient Details")
name = st.text_input("Name (optional):")
age = st.number_input("Age:", min_value=0, max_value=120, step=1)
weight = st.number_input("Weight (kg):", min_value=0.0, step=0.1)
height = st.number_input("Height (cm):", min_value=0.0, step=0.1)
issue = st.selectbox("Health Issue:", ["Heart", "Stomach", "Diabetes", "Other"])
description = st.text_area("Additional Information:")

st.subheader("AI Agent Configuration")
system_prompt = st.text_area("Define your AI Agent:", height=70, placeholder="Type your system prompt here...")

MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"]
MODEL_NAMES_OPENAI = ["gpt-4o-mini"]

provider = st.radio("Select Provider:", ("Groq", "OpenAI"))

if provider == "Groq":
    selected_model = st.selectbox("Select Groq Model:", MODEL_NAMES_GROQ)
elif provider == "OpenAI":
    selected_model = st.selectbox("Select OpenAI Model:", MODEL_NAMES_OPENAI)

allow_web_search = st.checkbox("Allow Web Search")

user_query = st.text_area("Enter your query:", height=150, placeholder="Ask anything!")

API_URL = "http://127.0.0.1:9999/chat"

if st.button("Ask Agent!"):
    if user_query.strip():
        # Combine health details and user query into one prompt
        combined_prompt = f"""
        Patient Information:
        Name: {name}
        Age: {age}
        Weight: {weight} kg
        Height: {height} cm
        Health Issue: {issue}
        Additional Description: {description}

        User Query: {user_query}

        Please provide health advice and recommendations.
        """

        payload = {
            "model_name": selected_model,
            "model_provider": provider,
            "system_prompt": system_prompt,
            "messages": [combined_prompt],
            "allow_search": allow_web_search
        }

        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            response_data = response.json()
            if "error" in response_data:
                st.error(response_data["error"])
            else:
                st.subheader("Agent Response")
                st.markdown(f"**Response:** {response_data}")
        else:
            st.error(f"Request failed with status {response.status_code}")
