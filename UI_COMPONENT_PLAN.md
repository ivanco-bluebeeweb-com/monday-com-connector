# monday.com Connector — UI Component Plan

## 1. Left Sidebar Architecture (slot="left")
- `align="stretch"` для всех форм и контейнеров.
- Верхний блок: Заголовок и текущие активные подключения.
- Блок первичного входа: Кнопка `Sign in with monday.com (OAuth / SSO)`.
- Блок ручного подключения: Форма API токена с нативными лейблами и плейсхолдерами.
- Инструкция вынесена в `_help_modal()`.
- Вторичная кнопка `App settings` строго в самом низу панели.
