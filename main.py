"""App entry point registering tools and panels for monday.com Connector."""
from app import ext
import handlers_connection as hc
import handlers_resources as hr
import panels

# Register connection tools
ext.register_tool(hc.connect_monday)
ext.register_tool(hc.list_connections)
ext.register_tool(hc.disconnect_monday)

# Register functional tools
ext.register_tool(hr.list_boards)
ext.register_tool(hr.get_board)
ext.register_tool(hr.create_board)
ext.register_tool(hr.list_items)
ext.register_tool(hr.get_item)
ext.register_tool(hr.create_item)
ext.register_tool(hr.update_item_column)
ext.register_tool(hr.delete_item)
ext.register_tool(hr.create_update)
ext.register_tool(hr.list_workspaces)
ext.register_tool(hr.create_webhook)
ext.register_tool(hr.audit_monday_health)

# Register panels
ext.register_panel(panels.main_panel, id="main")
ext.register_panel(panels.settings_panel, id="__panel__monday_com_settings")

if __name__ == "__main__":
    ext.run()
