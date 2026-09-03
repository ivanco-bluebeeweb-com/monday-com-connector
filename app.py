"""Imperal extension app definition for monday.com."""
from __future__ import annotations
from imperal_sdk import App

ext = App(
    name="monday.com",
    app_id="monday-com-connector",
    version="0.1.0",
    description="Connect and operate monday.com from Imperal Cloud."
)
chat = ext.chat
