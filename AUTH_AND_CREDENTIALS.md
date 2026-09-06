# monday.com Connector — Authentication & Credentials Standard

## 1. Supported Authentication Mechanisms
1. **Personal API Token (PAT)**:
   - Создается в monday.com: Аватар -> Разработчик -> Developer -> API Key.
   - Передается в заголовке `Authorization: Bearer <token>`.
2. **OAuth 2.0 Web Flow**:
   - Authorization URL: `https://auth.monday.com/oauth2/authorize`
   - Token URL: `https://auth.monday.com/oauth2/token`
   - Scopes: `boards:read`, `boards:write`, `workspaces:read`, `updates:read`, `updates:write`, `me:read`.
3. **Client Credentials (Enterprise Apps)**:
   - Доступно для внутренних корпоративных приложений.

## 2. Header & Token Lifecycle
- `Authorization: <token>`
- `API-Version: 2024-10`
- `Content-Type: application/json`
- Секреты хранятся в `ctx.secrets` под ключом `monday_connections`.
