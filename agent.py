import os, requests
from langchain_core.tools import tool

def fetch_live_weather(latitude: float, longitude: float):
    try:
        r = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": latitude, "longitude": longitude, "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"}, timeout=6)
        r.raise_for_status()
        return r.json().get("current", {})
    except Exception as exc:
        return {"error": str(exc)}

def build_dispatch_agent(db, retriever, user_role: str):
    @tool
    def query_fleet_telemetry(truck_id: str = "") -> str:
        """Query cold-chain fleet telemetry from SQL Server / SQLite."""
        rows = db.get_fleet_telemetry(user_role, truck_id or None)
        db.log_tool_call(user_role, "query_fleet_telemetry", {"truck_id": truck_id}, f"{len(rows)} rows")
        return str(rows)

    @tool
    def check_route_weather(latitude: float, longitude: float) -> str:
        """Fetch live ambient weather for GPS coordinates."""
        db.check_permission(user_role, "read_weather")
        w = fetch_live_weather(latitude, longitude)
        db.log_tool_call(user_role, "check_route_weather", {"lat": latitude, "lon": longitude}, str(w))
        return str(w)

    @tool
    def search_sop_rulebook(query: str) -> str:
        """Search Vector RAG SOP rulebooks for excursion procedures."""
        db.check_permission(user_role, "read_sop")
        docs = retriever.retrieve(query, top_k=2)
        db.log_tool_call(user_role, "search_sop_rulebook", {"query": query}, f"{len(docs)} SOPs")
        return str(docs)

    from langchain_openai import ChatOpenAI
    from langgraph.prebuilt import create_react_agent
    llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"), temperature=0)
    return create_react_agent(llm, tools=[query_fleet_telemetry, check_route_weather, search_sop_rulebook], prompt="You are a Cold Chain Dispatch Assistant. Verify telemetry, weather, and cite SOP IDs.")

def run_dispatch_query(db, retriever, user_role: str, query: str) -> str:
    if os.getenv("OPENAI_API_KEY"):
        agent = build_dispatch_agent(db, retriever, user_role)
        return agent.invoke({"messages": [("user", query)]})["messages"][-1].content
    rows = db.get_fleet_telemetry(user_role)
    alerts = [r for r in rows if r["status"] in {"EXCURSION", "WARNING"}]
    db.log_tool_call(user_role, "query_fleet_telemetry", {"mode": "demo"}, f"{len(alerts)} alerts")
    sops = retriever.retrieve(query, top_k=2)
    db.log_tool_call(user_role, "search_sop_rulebook", {"query": query}, f"{len(sops)} SOPs")
    lines = ["**Demo Mode (set OPENAI_API_KEY for full LangGraph LLM reasoning)**", f"- Active alerts: **{len(alerts)}** / {len(rows)} trucks"]
    for r in alerts:
        lines.append(f"  - `{r['truck_id']}` ({r['cargo_type']}): **{r['current_temp_c']}C** (allowed {r['min_temp_c']}C..{r['max_temp_c']}C) - `{r['status']}`")
    for d in sops:
        lines.append(f"- **{d['sop_id']}**: {d['text']}")
    return "\n".join(lines)
