import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import unquote

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

APP_ROOT = Path(__file__).parent
SERVERS_FILE = Path(os.getenv("SERVERS_FILE", APP_ROOT / "servers.json"))

app = FastAPI(title="Internal MCP Registry", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


def load_servers() -> Dict[str, Any]:
    with open(SERVERS_FILE, "r", encoding="utf-8") as f:
        payload = json.load(f)

    servers = payload.get("servers", [])
    by_name = {}
    for entry in servers:
        server = entry.get("server", {})
        if not entry.get("enabled", True):
            continue
        name = server.get("name")
        if not name:
            continue
        by_name[name] = entry
    return by_name


def public_entry(entry: Dict[str, Any]) -> Dict[str, Any]:
    # Return the metadata shape expected by registry consumers, while preserving
    # private governance metadata under _meta for your internal audit trail.
    return {
        "server": entry["server"],
        "_meta": entry.get("_meta", {}),
    }


@app.get("/healthz")
def healthz() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/v0.1/servers")
def list_servers(
    limit: int = Query(default=100, ge=1, le=500),
    cursor: Optional[str] = None,
) -> Dict[str, Any]:
    servers_by_name = load_servers()
    entries: List[Dict[str, Any]] = [public_entry(v) for v in servers_by_name.values()]

    # Simple non-paginated implementation. For 2-5 servers this is enough.
    entries = entries[:limit]
    return {
        "servers": entries,
        "metadata": {
            "count": len(entries),
            "nextCursor": None,
        },
    }


@app.get("/v0.1/servers/{server_name:path}/versions/latest")
def latest_version(server_name: str) -> Dict[str, Any]:
    name = unquote(server_name)
    servers_by_name = load_servers()
    entry = servers_by_name.get(name)
    if not entry:
        raise HTTPException(status_code=404, detail="Server not found")
    return public_entry(entry)


@app.get("/v0.1/servers/{server_name:path}/versions/{version}")
def specific_version(server_name: str, version: str) -> Dict[str, Any]:
    name = unquote(server_name)
    servers_by_name = load_servers()
    entry = servers_by_name.get(name)
    if not entry:
        raise HTTPException(status_code=404, detail="Server not found")

    server_version = entry.get("server", {}).get("version")
    if server_version != version and version != "latest":
        raise HTTPException(status_code=404, detail="Version not found")

    return public_entry(entry)
