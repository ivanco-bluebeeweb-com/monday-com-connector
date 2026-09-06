# monday.com Connector — Discovery & Feature Matrix

## 1. Classification of Capabilities

| Capability | Inbound (Imperal -> monday) | Outbound (monday -> Imperal) | Coverage |
| :--- | :---: | :---: | :---: |
| Workspaces | - | Read (List) | Read-only |
| Boards | Write (Create) | Read (List, Get) | Both |
| Items & Subitems | Write (Create, Update Column, Delete) | Read (List, Get) | Both |
| Updates (Comments) | Write (Post Update) | Read (List) | Both |
| Webhooks | Write (Create) | Receive (Events) | Both |
| Health Audit | Analytical (Board & Item Health) | - | Internal |

---

## 2. Feature Tiers

### Tier 1 — Core Essentials
- `connect_monday`: Подключение через API токен или OAuth 2.0.
- `list_workspaces`: Список рабочих пространств аккаунта.
- `list_boards`: Доски аккаунта с типами и статусами.
- `get_board`: Детальная структура доски со списком колонок и групп.
- `create_board`: Создание новой доски (public/private).
- `list_items`: Элементы доски со значениями колонок.
- `get_item`: Детальная карточка элемента.
- `create_item`: Создание нового элемента в группе.
- `update_item_column`: Обновление конкретного значения колонки.
- `delete_item`: Удаление элемента с доски.

### Tier 2 — Collaboration & Automation
- `create_update`: Публикация обновления/комментария к задаче.
- `create_webhook`: Регистрация вебхука на события доски.
- `audit_monday_health`: Value-add аудит структуры досок и зависших элементов.
