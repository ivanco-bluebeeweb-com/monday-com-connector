"""Panel UI for monday.com Connector."""
from __future__ import annotations
from imperal_sdk import ui
from app import ext
import handlers_connection as h

def _settings_button() -> ui.UINode:
    return ui.Button(
        "App settings",
        variant="secondary",
        size="sm",
        icon="settings",
        on_click=ui.Call("__monday_settings")
    )

def _help_modal() -> ui.UINode:
    return ui.Modal(
        trigger=ui.Button("How do I set this up?", variant="ghost", size="sm"),
        title="Connecting monday.com",
        children=[
            ui.Text(
                "1. Sign in to your monday.com account and go to Admin > API.\n"
                "2. Generate or copy your personal API token.\n"
                "3. Enter the connection label and token below.\n"
                "4. Click Connect monday.com to verify and save.",
                variant="body"
            )
        ]
    )

@ext.panel("monday_sidebar", slot="left")
async def monday_sidebar(ctx, **kwargs) -> ui.UINode:
    connections = await h._load_connections(ctx)
    conn_items = [
        ui.Text(c.get("label") or "monday.com Account", variant="body")
        for c in connections
    ] if connections else [ui.Text("No monday.com accounts connected yet.", variant="caption")]

    return ui.Stack(
        direction="v",
        gap=3,
        children=[
            ui.Text("monday.com", variant="heading"),
            ui.Stack(direction="v", gap=1, children=conn_items),
            ui.Divider(),
            ui.Form(
                submit_label="Connect monday.com",
                action=ui.Call("connect_monday"),
                children=[
                    ui.Stack(
                        direction="v",
                        gap=2,
                        children=[
                            ui.Stack(
                                direction="v",
                                gap=1,
                                children=[
                                    ui.Text("Account label", variant="label"),
                                    ui.Input(param_name="label", placeholder="e.g. Work Team")
                                ]
                            ),
                            ui.Stack(
                                direction="v",
                                gap=1,
                                children=[
                                    ui.Text("API Token", variant="label"),
                                    ui.Input(param_name="api_token", placeholder="monday.com v2 API Token")
                                ]
                            )
                        ]
                    )
                ]
            ),
            ui.Divider(),
            ui.Stack(direction="h", gap=2, children=[_settings_button(), _help_modal()])
        ]
    )
