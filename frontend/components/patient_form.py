import streamlit as st
from utils.backend_interface import add_patient

def render_patient_form():
    st.subheader("Add New Patient")
    
    with st.form("patient_form", clear_on_submit=True):
        name = st.text_input("Patient Name")
        age = st.number_input("Age", min_value=0, max_value=120, value=30)
        
        severity_help = "1: Minor, 5: Critical/Life-threatening"
        severity = st.slider("Severity Level", 1, 5, 3, help=severity_help)
        
        # Visual feedback for severity
        if severity <= 2:
            st.markdown("🟢 **Low Urgency**")
        elif severity == 3:
            st.markdown("🟡 **Moderate Urgency**")
        elif severity == 4:
            st.markdown("🟠 **High Urgency**")
        else:
            st.markdown("🔴 **CRITICAL**")

        submitted = st.form_submit_button("Add Patient")
        
        if submitted:
            if not name:
                st.error("Please enter a patient name.")
            else:
                with st.spinner("Adding patient..."):
                    response = add_patient(name, age, severity)
                    if "error" in response:
                        st.error(f"Error: {response['error']}")
                    else:
                        st.success(f"Patient {name} added to queue!")
                        st.rerun()
