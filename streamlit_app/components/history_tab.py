import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def history_tab():
    st.header("📜 History")

    if st.button("Load History"):

        with st.spinner("Loading history..."):
            response = requests.get(f"{API_URL}/history")

        if response.status_code == 200:

            history = response.json()

            if not history:
                st.info("No history found.")
                return

            for i, item in enumerate(reversed(history), 1):

                st.markdown(f"## History {i}")

                st.write("### 📅 Event")
                st.write(item["event_description"])

                st.write("### 🎯 Interests")
                st.write(", ".join(item["user_interests"]))

                st.write("### 🏷 Themes")
                st.write(", ".join(item["themes"]))

                st.write("### 💬 Conversation Starters")

                for starter in item["conversation_starters"]:
                    st.success(starter)

                st.divider()

        else:
            st.error(response.text)