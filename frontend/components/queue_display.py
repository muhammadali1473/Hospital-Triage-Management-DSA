import streamlit as st
from utils.backend_interface import get_queue, serve_patient
import time

def render_queue_display():
    st.subheader("Current Priority Queue")
    
    queue_data = get_queue()
    
    if isinstance(queue_data, dict) and "error" in queue_data:
        st.error(f"Failed to fetch queue: {queue_data['error']}")
        return

    if not queue_data:
        st.info("Queue is currently empty.")
        return

    # Serve button at the top
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("Serve Next Patient", type="primary", use_container_width=True):
            with st.spinner("Processing..."):
                response = serve_patient()
                if "error" in response:
                    st.error(response["error"])
                else:
                    served_patient = response.get("patient", {})
                    st.success(f"Serving: {served_patient.get('name', 'Unknown')}")
                    time.sleep(1) # Animation delay
                    st.rerun()

    # Display cards
    for i, patient in enumerate(queue_data):
        severity = patient.get("severity", 1)
        
        # Color coding
        border_color = "#28a745" # Green
        if severity == 3: border_color = "#ffc107" # Yellow
        elif severity == 4: border_color = "#fd7e14" # Orange
        elif severity == 5: border_color = "#dc3545" # Red
        
        with st.container():
            st.markdown(
                f"""
                <div style="
                    border-left: 5px solid {border_color};
                    padding: 10px;
                    background-color: #f8f9fa;
                    margin-bottom: 10px;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                    color: black;
                ">
                    <h4 style="margin: 0; color: #333;">{patient.get('name')} <span style="font-size: 0.8em; color: #666;">(ID: {patient.get('id')})</span></h4>
                    <p style="margin: 5px 0 0 0;">
                        <strong>Age:</strong> {patient.get('age')} | 
                        <strong>Severity:</strong> {severity} | 
                        <strong>Wait Time:</strong> {int((time.time() - patient.get('arrivalTime', 0))/60)} mins
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
