"""HTTP client for monday.com GraphQL API v2."""
from __future__ import annotations
import httpx
from typing import Any, Optional

DEFAULT_ENDPOINT = "https://api.monday.com/v2"

class MondayClient:
    def __init__(self, api_token: str):
        self.api_token = api_token.strip()
        self.headers = {
            "Authorization": self.api_token,
            "Content-Type": "application/json",
            "API-Version": "2024-04"
        }
        self.timeout = httpx.Timeout(30.0, connect=10.0)

    async def execute(self, query: str, variables: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        payload = {"query": query}
        if variables:
            payload["variables"] = variables
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(DEFAULT_ENDPOINT, json=payload, headers=self.headers)
            resp.raise_for_status()
            res_json = resp.json()
            if "errors" in res_json and res_json["errors"]:
                raise RuntimeError(f"monday.com GraphQL Error: {res_json['errors']}")
            return res_json.get("data", {})

    async def test_auth(self) -> dict[str, Any]:
        query = "query { me { id name email is_admin } }"
        data = await self.execute(query)
        return data.get("me", {})

    async def list_boards(self, limit: int = 25, page: int = 1, workspace_id: Optional[int] = None) -> list[dict[str, Any]]:
        ws_filter = f", workspace_ids: [{workspace_id}]" if workspace_id else ""
        query = f"""
        query {{
            boards(limit: {limit}, page: {page}{ws_filter}) {{
                id
                name
                state
                board_kind
                description
                workspace {{ id name }}
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("boards", [])

    async def get_board(self, board_id: int) -> dict[str, Any]:
        query = f"""
        query {{
            boards(ids: [{board_id}]) {{
                id
                name
                state
                description
                columns {{ id title type }}
                groups {{ id title color }}
            }}
        }}
        """
        data = await self.execute(query)
        boards = data.get("boards", [])
        return boards[0] if boards else {}

    async def create_board(self, name: str, board_kind: str = "public", workspace_id: Optional[int] = None) -> dict[str, Any]:
        ws_arg = f", workspace_id: {workspace_id}" if workspace_id else ""
        query = f"""
        mutation {{
            create_board(board_name: "{name}", board_kind: {board_kind}{ws_arg}) {{
                id
                name
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("create_board", {})

    async def list_items(self, board_id: int, limit: int = 50, cursor: Optional[str] = None) -> dict[str, Any]:
        cursor_arg = f', cursor: "{cursor}"' if cursor else ""
        query = f"""
        query {{
            boards(ids: [{board_id}]) {{
                items_page(limit: {limit}{cursor_arg}) {{
                    cursor
                    items {{
                        id
                        name
                        state
                        group {{ id title }}
                        column_values {{ id text value }}
                    }}
                }}
            }}
        }}
        """
        data = await self.execute(query)
        boards = data.get("boards", [])
        if boards and "items_page" in boards[0]:
            return boards[0]["items_page"]
        return {"items": [], "cursor": None}

    async def get_item(self, item_id: int) -> dict[str, Any]:
        query = f"""
        query {{
            items(ids: [{item_id}]) {{
                id
                name
                state
                board {{ id name }}
                group {{ id title }}
                column_values {{ id text value }}
                updates(limit: 10) {{ id body creator {{ name }} created_at }}
            }}
        }}
        """
        data = await self.execute(query)
        items = data.get("items", [])
        return items[0] if items else {}

    async def create_item(self, board_id: int, item_name: str, group_id: Optional[str] = None, column_values: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        group_arg = f', group_id: "{group_id}"' if group_id else ""
        import json
        vals_arg = f', column_values: {json.dumps(json.dumps(column_values))}' if column_values else ""
        query = f"""
        mutation {{
            create_item(board_id: {board_id}, item_name: "{item_name}"{group_arg}{vals_arg}) {{
                id
                name
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("create_item", {})

    async def update_item_column(self, board_id: int, item_id: int, column_id: str, value: str) -> dict[str, Any]:
        import json
        query = f"""
        mutation {{
            change_simple_column_value(board_id: {board_id}, item_id: {item_id}, column_id: "{column_id}", value: {json.dumps(value)}) {{
                id
                name
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("change_simple_column_value", {})

    async def delete_item(self, item_id: int) -> dict[str, Any]:
        query = f"""
        mutation {{
            delete_item(item_id: {item_id}) {{
                id
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("delete_item", {})

    async def create_update(self, item_id: int, body: str) -> dict[str, Any]:
        import json
        query = f"""
        mutation {{
            create_update(item_id: {item_id}, body: {json.dumps(body)}) {{
                id
                body
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("create_update", {})

    async def list_workspaces(self, limit: int = 50) -> list[dict[str, Any]]:
        query = f"""
        query {{
            workspaces(limit: {limit}) {{
                id
                name
                kind
                description
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("workspaces", [])

    async def create_webhook(self, board_id: int, url: str, event: str) -> dict[str, Any]:
        query = f"""
        mutation {{
            create_webhook(board_id: {board_id}, url: "{url}", event: {event}) {{
                id
                board_id
            }}
        }}
        """
        data = await self.execute(query)
        return data.get("create_webhook", {})
