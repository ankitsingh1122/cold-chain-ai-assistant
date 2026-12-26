import pandas as pd, streamlit as st
from dotenv import load_dotenv
from agent import run_dispatch_query
from db import ColdChainDB
from rag_sop import SOPRetriever

load_dotenv()
st.set_page_config(page_title="Cold Chain AI Dispatch Console", layout="wide")
st.title("Cold Chain Logistics — AI Dispatch Console")
st.caption("LangGraph ReAct Agent · SQL Telemetry · Vector RAG SOPs · RBAC Audit Trail")

db, retriever = ColdChainDB(), SOPRetriever()
with st.sidebar:
    role = st.selectbox("Active Role (RBAC)", ["operator", "supervisor", "admin"], index=1)

c1, c2 = st.columns([3, 2])
with c1:
    st.subheader("Live Fleet Telemetry")
    st.dataframe(pd.DataFrame(db.get_fleet_telemetry(role)), use_container_width=True)
    q = st.text_area("Dispatch Question", value="Which trucks have a temperature excursion right now and what SOP action should we take?")
    if st.button("Run Agent Analysis", type="primary"):
        st.markdown(run_dispatch_query(db, retriever, role, q))
with c2:
    st.subheader("Immutable LLM Tool Audit Trail")
    try:
        logs = db.get_audit_logs(role)
        st.dataframe(pd.DataFrame(logs), use_container_width=True) if logs else st.write("No tool calls logged yet.")
    except PermissionError as exc:
        st.warning(str(exc))
