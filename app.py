"""Extension declaration, capabilities, health check for monday.com Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "monday-com-connector",
    version="0.1.0",
    display_name="monday.com",
    icon="icon.svg",
    capabilities=["monday:manage"],
    description="Full-featured monday.com connector: boards, items, workspaces, updates, column values, and webhooks via GraphQL API v2."
)

chat = ChatExtension(ext)

# Declared secrets (migrated from imperal.json for SDK 6.21.0 build parity)
ext.secret(name='monday_connections', description='Stored encrypted connections and credentials for monday-com-connector', required=False)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("monday_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} monday.com connection(s) configured." if count else "Not connected yet."
    }
