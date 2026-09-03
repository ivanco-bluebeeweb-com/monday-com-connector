"""Main entrypoint for monday.com Connector."""
from __future__ import annotations
from app import ext
import handlers_connection as hc
import handlers_resources as hr
import panels
import panels_settings

# Register tools
ext.register_tool(
    name="connect_monday_com",
    handler=hc.connect_monday_com,
    description="Connect a monday.com workspace by saving an API key."
)
ext.register_tool(
    name="list_connections",
    handler=hc.list_connections,
    description="List connected monday.com workspaces."
)
ext.register_tool(
    name="disconnect_monday_com",
    handler=hc.disconnect_monday_com,
    description="Disconnect a monday.com workspace."
)
ext.register_tool(
    name="get_overview",
    handler=hr.get_overview,
    description="Read monday.com account overview and status."
)
ext.register_tool(
    name="audit_health",
    handler=hr.audit_health,
    description="Build health audit report for monday.com connection."
)
ext.register_tool(
    name="list_resources",
    handler=hr.list_resources,
    description="List resources in monday.com."
)
ext.register_tool(
    name="get_resource",
    handler=hr.get_resource,
    description="Get details of a monday.com resource."
)

if __name__ == "__main__":
    ext.run()
