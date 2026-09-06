# monday.com Connector — Preparation & Architecture

**Service**: monday.com (Work OS)  
**Target API**: monday.com GraphQL API v2  
**Endpoint**: `https://api.monday.com/v2`  
**API Version**: `2024-10` / `2025-01` (Mandatory header: `API-Version: 2024-10`)  
**Auth Endpoint**: `https://auth.monday.com/oauth2/authorize` & `https://auth.monday.com/oauth2/token`  
**Official Docs**: `https://developer.monday.com/api-reference/docs`

---

## 1. Executive Summary & Market Position
monday.com — один из ведущих мировых Work OS инструментов (~15% доли рынка) для управления проектами, операционными процессами, задачами и автоматизациями.
Коннектор Imperal Cloud предоставляет:
- Аутентификацию по Personal API Token и OAuth 2.0;
- Полное управление досками (Boards) и рабочими пространствами (Workspaces);
- CRUD элементов доски (Items), управление колонками и статусами;
- Публикацию и чтение обновлений (Updates / Activity Stream);
- Подписку на вебхуки изменений на доске;
- Value-add аудит здоровья структуры досок и элементов.

---

## 2. Ключевые архитектурные особенности API
1. **GraphQL API v2**: Все запросы отправляются методом POST на `https://api.monday.com/v2` с телом `{"query": "...", "variables": {...}}`.
2. **Mandatory API-Version**: monday.com требует явного указания версии в заголовках: `API-Version: 2024-10`.
3. **Complexity Budget**: API лимитирует запросы по очкам сложности (Complexity). Запросы должны запрашивать только необходимые поля и использовать лимиты (`limit: 25`).
4. **Column Values Parsing**: Значения колонок передаются как сериализованный JSON-словарь через `change_multiple_column_values`.
