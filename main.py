import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()
#st.write("DEBUG API KEY:", os.getenv("GROQ_API_KEY"))

# st.image("logo2.png",width=150)
# st.title("Mood-Mate")
# st.subheader("Your AI Wellness Buddy")


# Create two columns
col1, col2 = st.columns([1, 5])  # Adjust width ratio as needed

with col1:
    st.image("logo2.png", width=150)  # You can adjust the size

with col2:
    st.markdown("<h1 style='margin-bottom: 0;'>Mood-Mate</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='color: grey;'>Your AI Wellness Buddy</h4>", unsafe_allow_html=True)


mood=st.selectbox("How are you feeling today?",["Happy","Sad","Angry","Anxious","Calm","Tired"])

emoji_map = {
    "Happy": "😊😄🌞",
    "Sad": "😔😢🌧️",
    "Angry": "😠😡🔥",
    "Anxious": "😰😟💭",
    "Calm": "😌🌿🧘",
    "Tired": "😴🥱🌙"
}

st.markdown(f"#### {emoji_map[mood]} Feeling: {mood}")


journal=st.text_area("Want to journal anything today?",height=150)

persona=st.radio("Choose your Mood-Mate comapnion:",["Therapist","Cheerleader","Listener"])

user_input=st.text_input("Say something or ask for advice:")

system_prompts = {
    "Therapist": "You are a kind, empathetic therapist. Respond calmly and thoughtfully.",
    "Cheerleader": "You're a fun, energetic cheerleader. Be upbeat and positive!",
    "Listener": "You're a quiet, warm listener. Reflect and validate feelings without judgment."
}



GROQ_API_KEY = os.getenv("GROQ_API_KEY") # Replace with your key
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

# ------------------ API Request ------------------
# if st.button("Talk to MoodMate"):
#     if user_input.strip() == "":
#         st.warning("Please enter a message.")
#     else:
#         with st.spinner("Thinking..."):
#             payload = {
#                 "model": "llama3-8b-8192",  # or "llama3-70b-8192" if available
#                 "messages": [
#                     {"role": "system", "content": system_prompts[persona]},
#                     {"role": "user", "content": user_input}
#                 ],
#                 "temperature": 0.7
#             }

#             try:
#                 response = requests.post(GROQ_API_URL, headers=headers, json=payload)
#                 data = response.json()
#                 reply = data["choices"][0]["message"]["content"]
#                 st.markdown(f"**Mood-Mate ({persona})**: {reply}")

#             except Exception as e:
#                 st.error(f"An error occurred: {e}")


if st.button("Talk to MoodMate"):
    if user_input.strip() == "":
        st.warning("Please enter a message.")
    else:
        with st.spinner("Thinking..."):

            payload = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": system_prompts[persona]},
                    {"role": "user", "content": user_input}
                ]
            }

            try:
                response = requests.post(
                    GROQ_API_URL,
                    headers=headers,
                    json=payload
                )

                data = response.json()

                # DEBUG LINE
                #st.write("DEBUG Response:", data)

                # FIX: safely check choices
                if "choices" not in data:
                    st.error("API error: choices not returned")
                    st.stop()

                reply = data["choices"][0]["message"]["content"]
                st.markdown(f"**Mood-Mate ({persona})**: {reply}")

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")



# Custom background and logo CSS
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://i.pinimg.com/736x/bf/a0/1a/bfa01ac28f8bcd9eb7fdfc9d0a0fde0b.jpg");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

[data-testid="stSidebar"] {
    background-color: rgba(255,255,255,0.6);
}
</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)




