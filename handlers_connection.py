"""Connection lifecycle handlers for monday.com Connector."""
from __future__ import annotations
import json
import uuid
from imperal_sdk import ActionResult
from app import chat
from monday_client import MondayClient
from schemas import (
    ConnectMondayParams, ConnectionIdParams, ConnectionList,
    ConnectionRecord, ConnectResult, DeleteResult, NoParams
)

_SECRET_KEY = "monday_connections"

def _mask(v: str) -> str:
    return v[:4] + "…" + v[-4:] if len(v) > 8 else "***"

async def _load_connections(ctx) -> list[dict]:
    raw = await ctx.secrets.get(_SECRET_KEY)
    if not raw:
        return []
    try:
        data = json.loads(raw)
        return data if isinstance(data, list) else []
    except Exception:
        return []

async def _save_connections(ctx, conns: list[dict]) -> None:
    await ctx.secrets.set(_SECRET_KEY, json.dumps(conns))

async def resolve_connection(ctx, conn_id: str = "") -> dict:
    conns = await _load_connections(ctx)
    if not conns:
        raise ValueError("No monday.com connection found. Please connect your account first.")
    if conn_id:
        for c in conns:
            if c["id"] == conn_id:
                return c
        raise ValueError(f"Connection '{conn_id}' not found.")
    for c in conns:
        if c.get("is_active"):
            return c
    return conns[0]

@chat.function(
    "connect_monday",
    "Connect your own monday.com account by saving its API token.",
    action_type="write",
    chain_callable=True,
    event="monday-com-connector.connect_monday",
    effects=["create:connection"],
    data_model=ConnectResult
)
async def connect_monday(ctx, params: ConnectMondayParams) -> ActionResult:
    """Connect a monday.com account after validating API token."""
    client = MondayClient(api_token=params.api_token)
    try:
        await client.test_auth()
    except Exception as e:
        return ActionResult.error(f"Failed to authenticate with monday.com API v2: {e}")

    conn_id = str(uuid.uuid4())
    conns = await _load_connections(ctx)
    for c in conns:
        c["is_active"] = False

    new_conn = {
        "id": conn_id,
        "label": params.label or f"monday.com ({_mask(params.api_token)})",
        "api_token": params.api_token,
        "is_active": True,
    }
    conns.append(new_conn)
    await _save_connections(ctx, conns)
    return ActionResult.success(
        ConnectResult(id=conn_id, label=new_conn["label"], status="connected"),
        summary=f"Connected monday.com: {new_conn['label']}"
    )

@chat.function(
    "list_connections",
    "List the connected monday.com accounts.",
    action_type="read",
    chain_callable=True,
    data_model=ConnectionList
)
async def list_connections(ctx, params: NoParams) -> ActionResult:
    """List all saved monday.com connections."""
    conns = await _load_connections(ctx)
    records = [
        ConnectionRecord(
            id=c["id"],
            label=c.get("label", "monday.com"),
            api_token_preview=_mask(c.get("api_token", "")),
            is_active=c.get("is_active", False)
        )
        for c in conns
    ]
    return ActionResult.success(ConnectionList(connections=records, count=len(records)), summary=f"{len(records)} connection(s) found.")

@chat.function(
    "disconnect_monday",
    "Disconnect a monday.com account.",
    action_type="write",
    chain_callable=True,
    event="monday-com-connector.disconnect_monday",
    effects=["delete:connection"],
    data_model=DeleteResult
)
async def disconnect_monday(ctx, params: ConnectionIdParams) -> ActionResult:
    """Disconnect and remove a monday.com account."""
    conns = await _load_connections(ctx)
    filtered = [c for c in conns if c["id"] != params.connection_id]
    if len(filtered) == len(conns):
        return ActionResult.error(f"Connection '{params.connection_id}' not found.")
    if filtered and not any(c.get("is_active") for c in filtered):
        filtered[0]["is_active"] = True
    await _save_connections(ctx, filtered)
    return ActionResult.success(DeleteResult(connection_id=params.connection_id, status="disconnected"), summary=f"Disconnected {params.connection_id}.")
