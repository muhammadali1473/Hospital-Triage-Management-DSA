import streamlit as st
from utils.backend_interface import get_stats
import plotly.graph_objects as go

def render_statistics():
    st.subheader("Live Statistics")
    
    stats = get_stats()
    if isinstance(stats, dict) and "error" in stats:
        st.error("Could not load stats")
        return

    total = stats.get("total_patients", 0)
    critical = stats.get("critical_patients", 0)
    
    col1, col2 = st.columns(2)
    col1.metric("Total in Queue", total)
    col2.metric("Critical Patients", critical, delta_color="inverse")
    
    # Simple donut chart
    if total > 0:
        fig = go.Figure(data=[go.Pie(
            labels=['Critical', 'Non-Critical'],
            values=[critical, total - critical],
            hole=.3,
            marker_colors=['#dc3545', '#28a745']
        )])
        fig.update_layout(margin=dict(t=0, b=0, l=0, r=0), height=200)
        st.plotly_chart(fig, use_container_width=True)
