
import os
import streamlit as st
import google.genai as genai # Using the recommended generative AI library
import time # Added for retry mechanism

# The API key should be passed directly to GenerativeModel
model = genai.GenerativeModel("gemini-2.5-flash", api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(
    page_title="AI Learning Buddy Srija ",
    page_icon="🎓"
)

st.title("🎓 AI Learning Buddy Srija ")

topic = st.text_input("Enter a Topic")

option = st.selectbox(
    "Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    ]
)

if st.button("Generate"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    else:

        if option == "Explain Concept":
            prompt = f"Explain {topic} in simple language."

        elif option == "Real-Life Example":
            prompt = f"Give a real-life example of {topic}."

        elif option == "Generate Quiz":
            prompt = f"Create 5 MCQs on {topic} with answers."

        else:
            prompt = topic

        # --- Start of new retry logic for API calls ---
        max_retries = 3
        current_retry = 0
        delay = 5 # Initial delay in seconds
        response_generated = False
        final_response_text = ""

        while current_retry < max_retries:
            try:
                with st.spinner(f"Generating response (Attempt {current_retry + 1}/{max_retries})..."):
                    response = model.generate_content(prompt)
                    final_response_text = response.text
                response_generated = True
                break # Successfully generated response, exit loop
            except Exception as e:
                if "429" in str(e): # Check for rate limit error
                    current_retry += 1
                    if current_retry < max_retries:
                        st.warning(f"⚠️ API rate limit reached. Retrying in {delay} seconds (Attempt {current_retry + 1}/{max_retries})...")
                        time.sleep(delay)
                        delay *= 2 # Exponential backoff
                    else:
                        st.error("⚠️ API rate limit reached after multiple retries. Please try again later.")
                        break # Max retries exhausted
                else:
                    st.error(f"Something went wrong: {e}")
                    break # Other error, no retry for this specific issue

        if response_generated:
            st.write(final_response_text)
        # --- End of new retry logic ---
