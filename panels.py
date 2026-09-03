"""Panel UI for monday.com Connector."""
from __future__ import annotations
from imperal_sdk import ui
from app import ext

def _settings_button() -> ui.UINode:
    return ui.Button(
        "App settings",
        variant="secondary",
        size="sm",
        icon="settings",
        on_click=ui.Call("__panel__monday_com_settings")
    )

def _help_modal() -> ui.UINode:
    return ui.Modal(
        trigger=ui.Button("How do I set this up?", variant="ghost", size="sm"),
        title="Connecting monday.com",
        children=[
            ui.Text(
                "1. Sign in to your monday.com dashboard and navigate to API & Integrations Settings.\n"
                "2. Generate an API Key or Bearer Token with suitable permissions.\n"
                "3. Paste the API Key and optional Base URL into the form on the left.\n"
                "4. Click Connect monday.com to verify and save your credentials.",
                variant="body"
            )
        ]
    )

@ext.panel(slot="sidebar")
async def main_panel(ctx) -> ui.UINode:
    form = ui.Form(
        id="connect_monday_com_form",
        submit_label="Connect monday.com",
        action=ui.Call("connect_monday_com"),
        children=[
            ui.Input(
                name="label",
                label="Connection Label",
                placeholder="e.g. Production Account"
            ),
            ui.Input(
                name="api_key",
                label="API Key / Token",
                placeholder="Enter monday.com API Key or Bearer Token"
            ),
            ui.Input(
                name="base_url",
                label="Base URL (optional)",
                placeholder="https://monday.com"
            )
        ]
    )

    return ui.Stack(
        children=[
            ui.Heading("monday.com Connector", level=3),
            ui.Text("Connect and manage your monday.com workspace.", variant="caption"),
            ui.Divider(),
            form,
            ui.Divider(),
            _help_modal(),
            ui.Divider(),
            _settings_button()
        ]
    )
