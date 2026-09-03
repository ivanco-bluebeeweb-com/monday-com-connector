"""Pydantic schemas for monday.com Connector (GraphQL API v2)."""
from __future__ import annotations
from typing import Any, Optional, List, Dict
from pydantic import BaseModel, Field

class NoParams(BaseModel):
    """Empty parameter model."""
    pass

class ConnectionRecord(BaseModel):
    id: str = Field(description="Connection ID")
    label: str = Field(description="Connection label")
    api_token_preview: str = Field(description="Masked token preview")
    is_active: bool = Field(default=True, description="Active status")

class ConnectionList(BaseModel):
    connections: List[ConnectionRecord] = Field(default_factory=list)
    count: int = Field(default=0)

class ConnectResult(BaseModel):
    id: str = Field(description="Connection ID")
    label: str = Field(description="Connection label")
    status: str = Field(default="connected")

class DeleteResult(BaseModel):
    connection_id: str = Field(description="Deleted connection ID")
    status: str = Field(default="disconnected")

class ConnectMondayParams(BaseModel):
    label: str = Field(default="", description="Friendly connection label, e.g. Acme Monday.")
    api_token: str = Field(description="monday.com Personal API token (found in Developer / API settings).")

class ConnectionIdParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier (empty uses active connection).")

class ListBoardsParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    limit: int = Field(default=25, description="Maximum number of boards to return (1-100).")
    page: int = Field(default=1, description="Page number.")
    workspace_id: Optional[int] = Field(default=None, description="Optional workspace ID filter.")

class GetBoardParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    board_id: int = Field(description="Numeric Board ID.")

class CreateBoardParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    name: str = Field(description="Name of the new board.")
    board_kind: str = Field(default="public", description="Board kind: public, private, or share.")
    workspace_id: Optional[int] = Field(default=None, description="Optional workspace ID.")

class ListItemsParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    board_id: int = Field(description="Numeric Board ID.")
    limit: int = Field(default=50, description="Maximum number of items to return (1-100).")
    cursor: Optional[str] = Field(default=None, description="Pagination cursor.")

class GetItemParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    item_id: int = Field(description="Numeric Item ID.")

class CreateItemParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    board_id: int = Field(description="Numeric Board ID.")
    item_name: str = Field(description="Name/title of the item.")
    group_id: Optional[str] = Field(default=None, description="Optional group ID in the board.")
    column_values: Optional[dict[str, Any]] = Field(default=None, description="Dictionary of column values to set.")

class UpdateItemColumnParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    board_id: int = Field(description="Numeric Board ID.")
    item_id: int = Field(description="Numeric Item ID.")
    column_id: str = Field(description="Column ID to update.")
    value: str = Field(description="Raw column value string / JSON.")

class DeleteItemParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    item_id: int = Field(description="Numeric Item ID to delete.")

class CreateUpdateParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    item_id: int = Field(description="Numeric Item ID to attach update to.")
    body: str = Field(description="Text content of the update.")

class ListWorkspacesParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    limit: int = Field(default=25, description="Maximum number of workspaces to return (1-100).")
    page: int = Field(default=1, description="Page number.")

class CreateWebhookParams(BaseModel):
    connection_id: str = Field(default="", description="Connection identifier.")
    board_id: int = Field(description="Numeric Board ID.")
    url: str = Field(description="HTTPS callback endpoint URL.")
    event: str = Field(default="change_column_value", description="Event topic to subscribe to.")

class GenericDataResult(BaseModel):
    data: Any = Field(default=None)
    summary: str = Field(default="")
