"""Operation handlers for monday.com Connector."""
from __future__ import annotations
from imperal_sdk import ActionResult
from monday_client import MondayClient
from handlers_connection import resolve_connection
from schemas import (
    ListBoardsParams, GetBoardParams, CreateBoardParams,
    ListItemsParams, GetItemParams, CreateItemParams,
    UpdateItemColumnParams, DeleteItemParams, CreateUpdateParams,
    ListWorkspacesParams, CreateWebhookParams, ConnectionIdParams
)

async def _get_client(ctx, conn_id: str) -> MondayClient:
    conn = await resolve_connection(ctx, conn_id)
    return MondayClient(api_token=conn["api_token"])

async def list_boards(params: ListBoardsParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        boards = await client.list_boards(limit=params.limit, page=params.page, workspace_id=params.workspace_id)
        return ActionResult.ok({"boards": boards, "count": len(boards)})
    except Exception as e:
        return ActionResult.error(f"Failed to list boards: {e}")

async def get_board(params: GetBoardParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        board = await client.get_board(board_id=params.board_id)
        return ActionResult.ok(board)
    except Exception as e:
        return ActionResult.error(f"Failed to get board: {e}")

async def create_board(params: CreateBoardParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        board = await client.create_board(name=params.name, board_kind=params.board_kind, workspace_id=params.workspace_id)
        return ActionResult.ok(board, summary=f"Created board '{params.name}'")
    except Exception as e:
        return ActionResult.error(f"Failed to create board: {e}")

async def list_items(params: ListItemsParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        page = await client.list_items(board_id=params.board_id, limit=params.limit, cursor=params.cursor)
        return ActionResult.ok(page)
    except Exception as e:
        return ActionResult.error(f"Failed to list items: {e}")

async def get_item(params: GetItemParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        item = await client.get_item(item_id=params.item_id)
        return ActionResult.ok(item)
    except Exception as e:
        return ActionResult.error(f"Failed to get item: {e}")

async def create_item(params: CreateItemParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        item = await client.create_item(board_id=params.board_id, item_name=params.item_name, group_id=params.group_id, column_values=params.column_values)
        return ActionResult.ok(item, summary=f"Created item '{params.item_name}'")
    except Exception as e:
        return ActionResult.error(f"Failed to create item: {e}")

async def update_item_column(params: UpdateItemColumnParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        item = await client.update_item_column(board_id=params.board_id, item_id=params.item_id, column_id=params.column_id, value=params.value)
        return ActionResult.ok(item, summary=f"Updated item {params.item_id} column {params.column_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to update column: {e}")

async def delete_item(params: DeleteItemParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        res = await client.delete_item(item_id=params.item_id)
        return ActionResult.ok(res, summary=f"Deleted item {params.item_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to delete item: {e}")

async def create_update(params: CreateUpdateParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        up = await client.create_update(item_id=params.item_id, body=params.body)
        return ActionResult.ok(up, summary=f"Posted update to item {params.item_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to post update: {e}")

async def list_workspaces(params: ListWorkspacesParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        workspaces = await client.list_workspaces(limit=params.limit)
        return ActionResult.ok({"workspaces": workspaces, "count": len(workspaces)})
    except Exception as e:
        return ActionResult.error(f"Failed to list workspaces: {e}")

async def create_webhook(params: CreateWebhookParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        wh = await client.create_webhook(board_id=params.board_id, url=params.url, event=params.event)
        return ActionResult.ok(wh, summary=f"Registered webhook on board {params.board_id}")
    except Exception as e:
        return ActionResult.error(f"Failed to register webhook: {e}")

async def audit_monday_health(params: ConnectionIdParams, ctx) -> ActionResult:
    client = await _get_client(ctx, params.connection_id)
    try:
        user = await client.test_auth()
        boards = await client.list_boards(limit=50)
        workspaces = await client.list_workspaces(limit=50)
        return ActionResult.ok({
            "status": "healthy",
            "authenticated_user": user.get("name"),
            "email": user.get("email"),
            "boards_count": len(boards),
            "workspaces_count": len(workspaces)
        }, summary="monday.com health audit: connection active and responsive")
    except Exception as e:
        return ActionResult.error(f"monday.com health audit failed: {e}")
