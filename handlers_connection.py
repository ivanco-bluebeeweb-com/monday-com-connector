"""Connection lifecycle handlers for monday.com Connector."""
from __future__ import annotations
import json
import uuid
from imperal_sdk import ActionResult
from monday_client import MondayClient
from schemas import ConnectMondayParams, ConnectionIdParams, ConnectionList, ConnectionRecord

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

async def connect_monday(params: ConnectMondayParams, ctx) -> ActionResult:
    client = MondayClient(api_token=params.api_token)
    try:
        user_info = await client.test_auth()
    except Exception as e:
        return ActionResult.error(f"Failed to authenticate with monday.com: {e}")

    conns = await _load_connections(ctx)
    conn_id = f"monday_{uuid.uuid4().hex[:8]}"
    name = params.label or f"monday ({user_info.get('email', 'User')})"
    for c in conns:
        c["is_active"] = False

    new_conn = {
        "id": conn_id,
        "label": name,
        "api_token": params.api_token,
        "is_active": True,
        "user_name": user_info.get("name", ""),
        "email": user_info.get("email", "")
    }
    conns.append(new_conn)
    await _save_connections(ctx, conns)

    return ActionResult.ok({
        "connection_id": conn_id,
        "label": name,
        "user": user_info
    }, summary=f"Connected monday.com as {name}")

async def list_connections(params: ConnectionIdParams, ctx) -> ActionResult:
    conns = await _load_connections(ctx)
    records = [
        ConnectionRecord(
            id=c["id"],
            label=c.get("label", ""),
            masked_key=_mask(c.get("api_token", "")),
            is_active=c.get("is_active", False)
        )
        for c in conns
    ]
    return ActionResult.ok(ConnectionList(connections=records, total=len(records)).model_dump())

async def disconnect_monday(params: ConnectionIdParams, ctx) -> ActionResult:
    conns = await _load_connections(ctx)
    target = params.connection_id
    if not target:
        active = [c for c in conns if c.get("is_active")]
        if active:
            target = active[0]["id"]
        elif conns:
            target = conns[0]["id"]
    new_conns = [c for c in conns if c["id"] != target]
    if len(new_conns) == len(conns):
        return ActionResult.error(f"Connection '{target}' not found.")
    if new_conns and not any(c.get("is_active") for c in new_conns):
        new_conns[0]["is_active"] = True
    await _save_connections(ctx, new_conns)
    return ActionResult.ok({"disconnected_id": target}, summary="monday.com connection removed.")
