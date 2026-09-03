"""Settings panel for monday.com Connector."""
from __future__ import annotations
from imperal_sdk import ui
from app import ext

@ext.panel("monday_settings", slot="center")
async def monday_settings(ctx, **kwargs) -> ui.UINode:
    return ui.Stack(
        direction="v",
        gap=3,
        children=[
            ui.Text("monday.com Settings", variant="heading"),
            ui.Text("Configure default polling intervals and alert thresholds for monday.com integrations.", variant="body")
        ]
    )
