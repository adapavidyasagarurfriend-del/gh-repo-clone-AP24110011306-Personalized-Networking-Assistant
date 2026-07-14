import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def factcheck_tab():
    st.header("🔍 Fact Checker")

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("Check Facts"):
        if topic.strip() == "":
            st.warning("Please enter a topic.")
            return

        with st.spinner("Checking facts..."):

            response = requests.post(
                f"{API_URL}/fact-check",
                json={"topic": topic}
            )

        if response.status_code == 200:
            data = response.json()

            st.success("Fact Check Completed!")

            st.subheader("Topic")
            st.write(data["topic"])

            st.subheader("Summary")
            st.write(data["summary"])

            st.subheader("Source")
            st.write(data["source"])

        else:
            st.error(response.text)