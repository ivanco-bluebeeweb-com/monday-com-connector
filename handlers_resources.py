"""Operation handlers for monday.com Connector."""
from __future__ import annotations
from imperal_sdk import ActionResult
from app import chat
from monday_client import MondayClient
from handlers_connection import resolve_connection
from schemas import (
    ListBoardsParams, GetBoardParams, CreateBoardParams,
    ListItemsParams, GetItemParams, CreateItemParams,
    UpdateItemColumnParams, DeleteItemParams, CreateUpdateParams,
    ListWorkspacesParams, CreateWebhookParams, ConnectionIdParams,
    GenericDataResult
)

async def _get_client(ctx, conn_id: str) -> MondayClient:
    conn = await resolve_connection(ctx, conn_id)
    return MondayClient(api_token=conn["api_token"])

@chat.function("list_boards", "List monday.com boards.", action_type="read", chain_callable=True, data_model=GenericDataResult)
async def list_boards(ctx, params: ListBoardsParams) -> ActionResult:
    """List boards in monday.com workspace."""
    client = await _get_client(ctx, params.connection_id)
    try:
        boards = await client.list_boards(limit=params.limit, page=params.page, workspace_id=params.workspace_id)
        return ActionResult.success(GenericDataResult(data=boards, summary=f"Found {len(boards)} boards."), summary=f"Found {len(boards)} boards.")
    except Exception as e:
        return ActionResult.error(f"Failed to list boards: {e}")

@chat.function("get_board", "Read details of a monday.com board.", action_type="read", chain_callable=True, data_model=GenericDataResult)
async def get_board(ctx, params: GetBoardParams) -> ActionResult:
    """Read full details of a single board."""
    client = await _get_client(ctx, params.connection_id)
    try:
        board = await client.get_board(board_id=params.board_id)
        return ActionResult.success(GenericDataResult(data=board, summary=f"Retrieved board {params.board_id}."), summary=f"Retrieved board {params.board_id}.")
    except Exception as e:
        return ActionResult.error(f"Failed to get board: {e}")

@chat.function("create_board", "Create a new monday.com board.", action_type="write", chain_callable=True, event="monday-com-connector.create_board", effects=["create:board"], data_model=GenericDataResult)
async def create_board(ctx, params: CreateBoardParams) -> ActionResult:
    """Create a new public or private board."""
    client = await _get_client(ctx, params.connection_id)
    try:
        board = await client.create_board(name=params.name, board_kind=params.board_kind, workspace_id=params.workspace_id)
        return ActionResult.success(GenericDataResult(data=board, summary=f"Created board '{params.name}'"), summary=f"Created board '{params.name}'")
    except Exception as e:
        return ActionResult.error(f"Failed to create board: {e}")

@chat.function("list_items", "List items inside a monday.com board.", action_type="read", chain_callable=True, data_model=GenericDataResult)
async def list_items(ctx, params: ListItemsParams) -> ActionResult:
    """List items inside a board."""
    client = await _get_client(ctx, params.connection_id)
    try:
        items = await client.list_items(board_id=params.board_id, limit=params.limit, cursor=params.cursor)
        return ActionResult.success(GenericDataResult(data=items, summary=f"Found {len(items)} items."), summary=f"Found {len(items)} items.")
    except Exception as e:
        return ActionResult.error(f"Failed to list items: {e}")

@chat.function("get_item", "Read details of a monday.com item.", action_type="read", chain_callable=True, data_model=GenericDataResult)
async def get_item(ctx, params: GetItemParams) -> ActionResult:
    """Read one item in full."""
    client = await _get_client(ctx, params.connection_id)
    try:
        item = await client.get_item(item_id=params.item_id)
        return ActionResult.success(GenericDataResult(data=item, summary=f"Retrieved item {params.item_id}."), summary=f"Retrieved item {params.item_id}.")
    except Exception as e:
        return ActionResult.error(f"Failed to get item: {e}")

@chat.function("create_item", "Create a new item in a monday.com board.", action_type="write", chain_callable=True, event="monday-com-connector.create_item", effects=["create:item"], data_model=GenericDataResult)
async def create_item(ctx, params: CreateItemParams) -> ActionResult:
    """Create a new item."""
    client = await _get_client(ctx, params.connection_id)
    try:
        item = await client.create_item(board_id=params.board_id, item_name=params.item_name, group_id=params.group_id, column_values=params.column_values)
        return ActionResult.success(GenericDataResult(data=item, summary=f"Created item '{params.item_name}'"), summary=f"Created item '{params.item_name}'")
    except Exception as e:
        return ActionResult.error(f"Failed to create item: {e}")

@chat.function("update_item_column", "Update a column value on a monday.com item.", action_type="write", chain_callable=True, event="monday-com-connector.update_item_column", effects=["update:item"], data_model=GenericDataResult)
async def update_item_column(ctx, params: UpdateItemColumnParams) -> ActionResult:
    """Update column value."""
    client = await _get_client(ctx, params.connection_id)
    try:
        res = await client.update_item_column(board_id=params.board_id, item_id=params.item_id, column_id=params.column_id, value=params.value)
        return ActionResult.success(GenericDataResult(data=res, summary=f"Updated item {params.item_id}"), summary=f"Updated item {params.item_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to update column: {e}")

@chat.function("delete_item", "Delete an item from a monday.com board.", action_type="write", chain_callable=True, event="monday-com-connector.delete_item", effects=["delete:item"], data_model=GenericDataResult)
async def delete_item(ctx, params: DeleteItemParams) -> ActionResult:
    """Delete an item."""
    client = await _get_client(ctx, params.connection_id)
    try:
        res = await client.delete_item(item_id=params.item_id)
        return ActionResult.success(GenericDataResult(data=res, summary=f"Deleted item {params.item_id}"), summary=f"Deleted item {params.item_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to delete item: {e}")

@chat.function("create_update", "Post an update/comment to a monday.com item.", action_type="write", chain_callable=True, event="monday-com-connector.create_update", effects=["create:update"], data_model=GenericDataResult)
async def create_update(ctx, params: CreateUpdateParams) -> ActionResult:
    """Post update to item."""
    client = await _get_client(ctx, params.connection_id)
    try:
        update = await client.create_update(item_id=params.item_id, body=params.body)
        return ActionResult.success(GenericDataResult(data=update, summary=f"Posted update to item {params.item_id}"), summary=f"Posted update to item {params.item_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to post update: {e}")

@chat.function("list_workspaces", "List monday.com workspaces.", action_type="read", chain_callable=True, data_model=GenericDataResult)
async def list_workspaces(ctx, params: ListWorkspacesParams) -> ActionResult:
    """List workspaces."""
    client = await _get_client(ctx, params.connection_id)
    try:
        ws = await client.list_workspaces(limit=params.limit, page=params.page)
        return ActionResult.success(GenericDataResult(data=ws, summary=f"Found {len(ws)} workspaces."), summary=f"Found {len(ws)} workspaces.")
    except Exception as e:
        return ActionResult.error(f"Failed to list workspaces: {e}")

@chat.function("create_webhook", "Register a webhook subscription on a monday.com board.", action_type="write", chain_callable=True, event="monday-com-connector.create_webhook", effects=["create:webhook"], data_model=GenericDataResult)
async def create_webhook(ctx, params: CreateWebhookParams) -> ActionResult:
    """Register webhook."""
    client = await _get_client(ctx, params.connection_id)
    try:
        wh = await client.create_webhook(board_id=params.board_id, url=params.url, event=params.event)
        return ActionResult.success(GenericDataResult(data=wh, summary=f"Created webhook on board {params.board_id}"), summary=f"Created webhook on board {params.board_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to create webhook: {e}")

@chat.function("audit_monday_health", "Audit connectivity and resource metrics for monday.com.", action_type="read", chain_callable=True, data_model=GenericDataResult)
async def audit_monday_health(ctx, params: ConnectionIdParams) -> ActionResult:
    """Audit health and connection."""
    client = await _get_client(ctx, params.connection_id)
    try:
        user = await client.test_auth()
        boards = await client.list_boards(limit=5)
        report = {
            "authenticated": True,
            "user": user,
            "sample_boards_count": len(boards),
            "status": "healthy"
        }
        return ActionResult.success(GenericDataResult(data=report, summary="monday.com connection is healthy."), summary="monday.com connection is healthy.")
    except Exception as e:
        return ActionResult.error(f"monday.com health check failed: {e}")
