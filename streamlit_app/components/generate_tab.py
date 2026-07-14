import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def show():

    st.header("🎯 Generate Conversation Starters")

    event = st.text_area(
        "Event Description",
        placeholder="Example: AI Conference on Machine Learning"
    )

    interests = st.text_input(
        "Your Interests (comma separated)",
        placeholder="Python, AI, Networking"
    )

    if st.button("Generate"):

        if not event or not interests:
            st.warning("Please fill all fields.")
            return

        payload = {
            "event_description": event,
            "user_interests": [
                i.strip() for i in interests.split(",")
            ]
        }

        response = requests.post(
            f"{API_URL}/generate",
            json=payload
        )

        if response.status_code == 200:

            data = response.json()

            st.success("Conversation starters generated!")

            st.subheader("Themes")

            for theme in data["themes"]:
                st.write(f"✅ {theme}")

            st.subheader("Conversation Starters")

            for starter in data["conversation_starters"]:
                st.write(f"💬 {starter}")

        else:
            st.error(response.text)