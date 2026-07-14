import streamlit as st

from components.generate_tab import show as generate_tab

st.set_page_config(
    page_title="Personalized Networking Assistant",
    page_icon="🤝",
    layout="wide"
)

st.title("🤝 Personalized Networking Assistant")

tab1, tab2, tab3 = st.tabs([
    "Generate",
    "Fact Check",
    "History"
])

with tab1:
    generate_tab()

from components.factcheck_tab import factcheck_tab
from components.history_tab import history_tab

with tab2:
    factcheck_tab()

with tab3:
    history_tab()