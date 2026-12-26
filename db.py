import json, os, sqlite3
from datetime import datetime, timezone

ROLE_PERMISSIONS = {
    "operator": {"read_telemetry", "read_sop", "read_weather"},
    "supervisor": {"read_telemetry", "read_sop", "read_weather", "read_audit"},
    "admin": {"read_telemetry", "read_sop", "read_weather", "read_audit"},
}

SAMPLE_FLEET = [
    ("TRK-101", "Pharma Vaccines", 2.0, 8.0, 9.4, 28.6139, 77.2090, "Delhi-Jaipur NH48", "EXCURSION"),
    ("TRK-204", "Frozen Seafood", -22.0, -18.0, -19.2, 19.0760, 72.8777, "Mumbai-Pune Expy", "NORMAL"),
    ("TRK-309", "Chilled Dairy", 0.0, 4.0, 5.1, 25.5941, 85.1376, "Patna-Varanasi NH19", "WARNING"),
    ("TRK-412", "Biologics Insulin", 2.0, 8.0, 4.3, 12.9716, 77.5946, "Bengaluru-Chennai NH44", "NORMAL"),
]

class ColdChainDB:
    def __init__(self, sqlite_path="cold_chain_demo.db"):
        self.sql_server_conn_str = os.getenv("SQL_SERVER_CONN_STR", "").strip()
        self.sqlite_path = sqlite_path
        self._init_sqlite()

    def _connect(self):
        conn = sqlite3.connect(self.sqlite_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_sqlite(self):
        with self._connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS fleet_telemetry (
                truck_id TEXT PRIMARY KEY, cargo_type TEXT, min_temp_c REAL,
                max_temp_c REAL, current_temp_c REAL, latitude REAL,
                longitude REAL, route TEXT, status TEXT)""")
            conn.execute("""CREATE TABLE IF NOT EXISTS llm_tool_audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp_utc TEXT,
                user_role TEXT, tool_name TEXT, tool_input TEXT, output_summary TEXT)""")
            if conn.execute("SELECT COUNT(*) FROM fleet_telemetry").fetchone()[0] == 0:
                conn.executemany("INSERT INTO fleet_telemetry VALUES (?,?,?,?,?,?,?,?,?)", SAMPLE_FLEET)

    def check_permission(self, role, perm):
        if perm not in ROLE_PERMISSIONS.get(role.lower(), set()):
            raise PermissionError(f"Role '{role}' is not authorized for '{perm}'.")

    def get_fleet_telemetry(self, role, truck_id=None):
        self.check_permission(role, "read_telemetry")
        if self.sql_server_conn_str:
            import pyodbc
            with pyodbc.connect(self.sql_server_conn_str) as conn:
                cur = conn.cursor()
                cur.execute("SELECT * FROM fleet_telemetry WHERE truck_id = ?" if truck_id else "SELECT * FROM fleet_telemetry", (truck_id,) if truck_id else ())
                cols = [c[0] for c in cur.description]
                return [dict(zip(cols, r)) for r in cur.fetchall()]
        with self._connect() as conn:
            q = "SELECT * FROM fleet_telemetry WHERE truck_id = ?" if truck_id else "SELECT * FROM fleet_telemetry"
            rows = conn.execute(q, (truck_id.upper(),) if truck_id else ()).fetchall()
            return [dict(r) for r in rows]

    def log_tool_call(self, role, tool_name, tool_input, summary):
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO llm_tool_audit_log (timestamp_utc, user_role, tool_name, tool_input, output_summary) VALUES (?,?,?,?,?)",
                (datetime.now(timezone.utc).isoformat(), role, tool_name, json.dumps(tool_input, default=str), summary[:400]),
            )

    def get_audit_logs(self, role, limit=25):
        self.check_permission(role, "read_audit")
        with self._connect() as conn:
            return [dict(r) for r in conn.execute("SELECT * FROM llm_tool_audit_log ORDER BY id DESC LIMIT ?", (limit,)).fetchall()]
