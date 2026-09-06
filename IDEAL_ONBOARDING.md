# monday.com Connector — Ideal Onboarding Flow

## 1. User Journey
1. Пользователь открывает monday.com Connector.
2. Выбирает удобный способ: OAuth SSO, Personal API Token или Enterprise App.
3. Вводит API токен или проходит веб-авторизацию.
4. Коннектор проверяет валидность токена запросом `query { me { id name email } }`.
5. Успешный онбординг: доски и задачи мгновенно доступны в сайдбаре.
