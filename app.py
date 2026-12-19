
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

# Page settings
st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="📚"
)

# Website heading
st.title("📚 AI Study Buddy")
st.subheader("Your Personal AI Learning Assistant")
st.write("Ask questions and learn new topics with AI!")

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Store chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Take user question
prompt = st.chat_input("Ask your study question...")

if prompt:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Prepare conversation history
    conversation = ""

    for message in st.session_state.messages:
        conversation += (
            f'{message["role"]}: {message["content"]}\n'
        )

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation,
                    config={
                        "max_output_tokens": 300,
                        "temperature": 0.5
                    }
                )

                answer = response.text

                if not answer:
                    answer = "Sorry, I could not generate an answer. Please try again."

                st.write(answer)

                # Save assistant response
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
