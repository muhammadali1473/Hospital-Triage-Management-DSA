import streamlit as st
import os

# Set page config MUST be the first Streamlit command
st.set_page_config(
    page_title="Hospital Emergency Queue",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for medical theme
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main .block-container {
        padding-top: 2rem;
    }
    h1 {
        color: #0d6efd;
    }
    .stButton>button {
        border-radius: 20px;
    }
</style>
""", unsafe_allow_html=True)

from components.patient_form import render_patient_form
from components.queue_display import render_queue_display
from components.statistics import render_statistics

def main():
    st.title("🏥 Emergency Room Triage System")
    st.markdown("---")

    # Sidebar for actions
    with st.sidebar:
        st.header("Actions")
        render_patient_form()
        
        st.markdown("---")
        st.info("System Status: Online 🟢")

    # Main layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        render_queue_display()
        
    with col2:
        render_statistics()
        
        with st.expander("ℹ️ Triage Guidelines"):
            st.markdown("""
            **Severity Levels:**
            - **5 (Critical):** Immediate life-threatening condition.
            - **4 (High):** Severe pain/illness, requires rapid care.
            - **3 (Moderate):** Urgent but stable.
            - **1-2 (Low):** Non-urgent conditions.
            """)

if __name__ == "__main__":
    main()
