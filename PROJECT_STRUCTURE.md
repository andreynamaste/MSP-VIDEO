# 📁 Структура проекта WordPress MCP Server

## Файлы проекта

```
wordpress-mcp-server/
├── 📄 mcp_sse_server.py          # Стандартная версия с SSE транспортом
├── 📄 mcp_fastmcp_server.py      # FastMCP версия (рекомендуется)
├── 📄 requirements.txt           # Python зависимости
├── 📄 install.sh                 # Автоматическая установка (Ubuntu/Linux)
├── 📄 README.md                  # Полная документация
├── 📄 QUICKSTART.md              # Быстрый старт
├── 📄 CHANGELOG.md               # История изменений
└── 📄 PROJECT_STRUCTURE.md       # Этот файл
```

## 📄 Описание файлов

### 1. `mcp_sse_server.py`
**Назначение:** Полная версия MCP сервера с SSE транспортом  
**Размер:** ~600 строк кода  
**Использует:**
- `mcp.server.Server` - MCP сервер
- `mcp.server.sse.SseServerTransport` - SSE транспорт
- `starlette` - ASGI фреймворк
- `uvicorn` - ASGI сервер

**Endpoints:**
- `GET /` - Информация о сервере
- `GET /health` - Health check
- `GET /sse` - SSE endpoint для ChatGPT
- `POST /messages` - POST endpoint для MCP сообщений

**Когда использовать:**
- ✅ Нужен полный контроль над сервером
- ✅ Требуется кастомизация
- ✅ Опытный разработчик
- ✅ Production с автоматической установкой

### 2. `mcp_fastmcp_server.py`
**Назначение:** Упрощенная версия с FastMCP  
**Размер:** ~400 строк кода  
**Использует:**
- `fastmcp.FastMCP` - Упрощенный MCP фреймворк
- Автоматическая настройка транспорта

**Когда использовать:**
- ✅ Начинающий разработчик
- ✅ Быстрая разработка
- ✅ Простая настройка
- ✅ Следование официальной документации MCP
- ✅ **РЕКОМЕНДУЕТСЯ ДЛЯ СТАРТА**

### 3. `requirements.txt`
**Назначение:** Список Python зависимостей  

**Зависимости:**
```txt
mcp>=1.0.0                      # MCP SDK
starlette>=0.27.0               # Для mcp_sse_server.py
uvicorn[standard]>=0.24.0       # ASGI сервер
fastmcp>=0.1.0                  # Для mcp_fastmcp_server.py
httpx>=0.25.0                   # HTTP клиент для WordPress API
python-dotenv>=1.0.0            # .env файлы (опционально)
```

### 4. `install.sh`
**Назначение:** Автоматическая установка на Ubuntu/Linux  
**Размер:** ~200 строк  

**Что делает:**
1. ✅ Обновляет систему
2. ✅ Устанавливает зависимости (Python, pip, venv)
3. ✅ Создает директорию `/opt/wordpress-mcp-server`
4. ✅ Создает виртуальное окружение Python
5. ✅ Устанавливает Python пакеты
6. ✅ Создает systemd сервис
7. ✅ Настраивает firewall (UFW)
8. ✅ Запускает MCP сервер
9. ✅ Устанавливает Cloudflare Tunnel
10. ✅ Выдает HTTPS URL для ChatGPT

**Требования:**
- Ubuntu 20.04+ или Debian
- sudo права
- Интернет соединение

**Использование:**
```bash
chmod +x install.sh
sudo ./install.sh
```

### 5. `README.md`
**Назначение:** Полная документация проекта  
**Размер:** ~800 строк  

**Содержит:**
- 📖 Описание проекта
- 🚀 Быстрый старт (два варианта)
- 🔐 Настройка WordPress (Application Password)
- 🏗️ Архитектура системы
- 🛠️ Документация по 4 инструментам
- 📊 Управление сервером (systemd команды)
- 🔍 Тестирование endpoints
- 🐛 Решение проблем
- 📦 Требования и зависимости
- 🔒 Безопасность
- 💡 Примеры использования

### 6. `QUICKSTART.md`
**Назначение:** Быстрый старт для новичков  
**Размер:** ~200 строк  

**Содержит:**
- ⚡ Быстрая установка (5 минут)
- 🎯 Выбор версии (FastMCP vs SSE)
- 📝 Пошаговая настройка WordPress
- 🌐 Запуск и подключение к ChatGPT
- ✅ Проверка работы
- 🐛 Быстрое решение типичных проблем

### 7. `CHANGELOG.md`
**Назначение:** История изменений и соответствие документации  
**Размер:** ~300 строк  

**Содержит:**
- ❌ Что было неправильно в первой версии
- ✅ Исправления согласно MCP SDK документации
- 📦 Обновленные зависимости
- 🏗️ Сравнение архитектур
- 📝 Ключевые изменения в коде
- 🎯 Рекомендации по выбору версии

### 8. `PROJECT_STRUCTURE.md`
**Назначение:** Этот файл - структура и описание проекта

## 🔧 WordPress API Client

Оба сервера используют один и тот же класс `WordPressMCP` для работы с WordPress REST API:

```python
class WordPressMCP:
    def __init__(base_url, username, password)
    async def create_post(title, content, excerpt, status)
    async def update_post(post_id, title, content, excerpt)
    async def get_posts(per_page, page)
    async def delete_post(post_id)
    async def close()
```

**Особенности:**
- ✅ Async HTTP клиент (`httpx`)
- ✅ Basic Authentication
- ✅ Обработка ошибок
- ✅ Логирование всех операций
- ✅ Форматирование ответов

## 🛠️ Инструменты MCP

Оба сервера предоставляют 4 инструмента:

### 1. `create_post`
**Входные параметры:**
- `title: str` (обязательно)
- `content: str` (обязательно)
- `excerpt: str` (опционально)
- `status: str` (опционально: publish/draft/private)

**Возврат:**
```json
{
  "success": true,
  "post_id": 123,
  "url": "https://...",
  "message": "Post created successfully"
}
```

### 2. `update_post`
**Входные параметры:**
- `post_id: int` (обязательно)
- `title: str` (опционально)
- `content: str` (опционально)
- `excerpt: str` (опционально)

**Возврат:**
```json
{
  "success": true,
  "post_id": 123,
  "url": "https://...",
  "message": "Post updated successfully"
}
```

### 3. `get_posts`
**Входные параметры:**
- `per_page: int` (опционально: 1-100, default 10)
- `page: int` (опционально: default 1)

**Возврат:**
```json
{
  "success": true,
  "posts": [
    {
      "id": 123,
      "title": "...",
      "excerpt": "...",
      "url": "https://...",
      "status": "publish",
      "date": "2024-01-15T10:30:00"
    }
  ],
  "count": 10,
  "message": "Retrieved 10 posts"
}
```

### 4. `delete_post`
**Входные параметры:**
- `post_id: int` (обязательно)

**Возврат:**
```json
{
  "success": true,
  "post_id": 123,
  "message": "Post deleted successfully"
}
```

## 🚀 Workflow использования

### 1. Разработка (локально)

```bash
# Клонировать/скопировать файлы
git clone ... или копировать вручную

# Выбрать версию
cd wordpress-mcp-server

# Установить зависимости
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Настроить credentials
nano mcp_fastmcp_server.py  # или mcp_sse_server.py

# Запустить
python mcp_fastmcp_server.py
```

### 2. Тестирование

```bash
# Health check
curl http://localhost:8000/health

# Server info
curl http://localhost:8000/

# SSE stream
curl -N http://localhost:8000/sse
```

### 3. Production (Ubuntu сервер)

```bash
# Скопировать файлы на сервер
scp -r * user@server:~/wordpress-mcp-server/

# SSH на сервер
ssh user@server

# Запустить автоматическую установку
cd ~/wordpress-mcp-server
chmod +x install.sh
sudo ./install.sh
```

### 4. Cloudflare Tunnel

```bash
# Установить (если не через install.sh)
wget https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared-linux-amd64
sudo mv cloudflared-linux-amd64 /usr/local/bin/cloudflared

# Запустить туннель
cloudflared tunnel --url http://localhost:8000

# Скопировать URL
# https://random-words-1234.trycloudflare.com
```

### 5. Подключение ChatGPT

```
1. ChatGPT → Settings → Integrations
2. Add MCP Server
3. URL: https://your-url.trycloudflare.com/sse
4. Save
```

### 6. Использование

```
ChatGPT: "Создай пост о AI на моем WordPress"
→ MCP Server получает запрос
→ Вызывает create_post
→ Отправляет к WordPress API
→ Возвращает результат ChatGPT
```

## 📊 Сравнение версий

| Характеристика | mcp_sse_server.py | mcp_fastmcp_server.py |
|----------------|-------------------|----------------------|
| Сложность | ⭐⭐⭐⭐ Сложная | ⭐⭐ Простая |
| Строк кода | ~600 | ~400 |
| Зависимости | starlette, uvicorn, mcp | fastmcp, httpx |
| Контроль | 🔧 Полный | 🎯 Автоматический |
| Кастомизация | ✅ Легко | ⚠️ Ограничено |
| Для новичков | ❌ Сложно | ✅ Идеально |
| Production | ✅ С install.sh | ✅ Вручную |
| Документация MCP | ✅ Следует | ✅ Рекомендовано |

## 🎯 Рекомендации

### Начинающим:
👉 **mcp_fastmcp_server.py**
- Простой код
- Быстрый старт
- Рекомендовано в документации

### Опытным:
👉 **mcp_sse_server.py**
- Полный контроль
- Кастомизация
- Production-ready с systemd

### Production:
👉 **install.sh + mcp_sse_server.py**
- Автоматическая установка
- Systemd сервис
- Логирование
- Cloudflare Tunnel

## 📝 Конфигурация

Оба сервера требуют настройки в начале файла:

```python
WORDPRESS_URL = "https://your-wordpress-site.com/"
WORDPRESS_USERNAME = "your-username"
WORDPRESS_PASSWORD = "your-application-password"
```

**Альтернативно:** Использовать `.env` файл (требует `python-dotenv`):

```bash
# .env
WORDPRESS_URL=https://your-site.com/
WORDPRESS_USERNAME=admin
WORDPRESS_PASSWORD=abcd efgh ijkl mnop
```

```python
# В коде
from dotenv import load_dotenv
import os

load_dotenv()
WORDPRESS_URL = os.getenv("WORDPRESS_URL")
WORDPRESS_USERNAME = os.getenv("WORDPRESS_USERNAME")
WORDPRESS_PASSWORD = os.getenv("WORDPRESS_PASSWORD")
```

## 🔒 Безопасность

### Обе версии:
- ✅ Application Passwords (не основной пароль)
- ✅ Basic Auth через HTTPS
- ✅ HTTPS через Cloudflare Tunnel
- ✅ Валидация входных данных

### Дополнительно для production:
- ✅ UFW Firewall (через install.sh)
- ✅ Systemd сервис (изолированный процесс)
- ✅ .env файлы (не хранить пароли в коде)
- ✅ Отдельный WordPress пользователь (минимальные права)

## 📚 Дополнительные файлы (опционально)

Вы можете создать:

### `.gitignore`
```
venv/
__pycache__/
*.pyc
.env
*.log
cloudflared.log
```

### `docker-compose.yml` (для Docker)
```yaml
version: '3.8'
services:
  mcp-server:
    build: .
    ports:
      - "8000:8000"
    environment:
      - WORDPRESS_URL=${WORDPRESS_URL}
      - WORDPRESS_USERNAME=${WORDPRESS_USERNAME}
      - WORDPRESS_PASSWORD=${WORDPRESS_PASSWORD}
```

### `Dockerfile`
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY mcp_fastmcp_server.py .
CMD ["python", "mcp_fastmcp_server.py"]
```

## ✅ Чеклист установки

- [ ] Скопировать все файлы
- [ ] Выбрать версию (FastMCP или SSE)
- [ ] Создать Application Password в WordPress
- [ ] Настроить credentials в коде
- [ ] Создать виртуальное окружение Python
- [ ] Установить зависимости
- [ ] Запустить сервер
- [ ] Проверить health endpoint
- [ ] Установить Cloudflare Tunnel
- [ ] Получить HTTPS URL
- [ ] Подключить к ChatGPT
- [ ] Протестировать создание поста
- [ ] Настроить systemd (опционально)
- [ ] Настроить автозапуск (опционально)

---

**Проект готов к использованию! 🎉**

Следуйте `QUICKSTART.md` для быстрого старта или `README.md` для полной документации.

