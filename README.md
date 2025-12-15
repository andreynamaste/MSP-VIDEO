# WordPress MCP Server

MCP (Model Context Protocol) сервер для управления WordPress постами через ChatGPT.

## 🎯 Что это?

Позволяет ChatGPT создавать, обновлять, получать и удалять посты на вашем WordPress сайте.

## 📦 Две версии сервера

Проект включает **две версии** MCP сервера:

### 1. **mcp_sse_server.py** - Полная версия
- ✅ Использует стандартный MCP SDK с SSE транспортом
- ✅ Полный контроль над всеми аспектами сервера
- ✅ Starlette + Uvicorn
- ⚠️ Более сложная настройка

### 2. **mcp_fastmcp_server.py** - Упрощенная версия (РЕКОМЕНДУЕТСЯ)
- ✅ Использует FastMCP (рекомендовано в документации)
- ✅ Простой и понятный код
- ✅ Автоматическая настройка транспорта
- ✅ Быстрая разработка
- ✅ **Рекомендуется для начинающих**

## 🚀 Быстрый старт

### Вариант A: FastMCP (Рекомендуется)

```bash
# 1. Скопируйте файлы на сервер
mkdir -p ~/wordpress-mcp-project
cd ~/wordpress-mcp-project

# 2. Настройте credentials в mcp_fastmcp_server.py
nano mcp_fastmcp_server.py
# Измените:
# WORDPRESS_URL = "https://your-wordpress-site.com/"
# WORDPRESS_USERNAME = "your-username"
# WORDPRESS_PASSWORD = "your-application-password"

# 3. Установите зависимости
python3 -m venv venv
source venv/bin/activate
pip install fastmcp httpx python-dotenv

# 4. Запустите сервер
python mcp_fastmcp_server.py
```

### Вариант B: Полная версия с SSE

```bash
# Используйте install.sh для автоматической установки
chmod +x install.sh
sudo ./install.sh
```

## 🔐 Настройка WordPress

### Получение Application Password:

1. Войдите в админку WordPress
2. Откройте **Пользователи → Ваш профиль**
3. Прокрутите вниз до секции **Application Passwords**
4. Введите название приложения (например "MCP Server")
5. Нажмите **Add New Application Password**
6. Скопируйте сгенерированный пароль (он будет показан только один раз!)
7. Используйте этот пароль в `WORDPRESS_PASSWORD`

### Включите WordPress REST API:

WordPress REST API включен по умолчанию с версии 4.7+. Проверьте доступность:

```bash
curl https://your-wordpress-site.com/wp-json/wp/v2/posts
```

Если получите JSON ответ - API работает!

## 📝 Конфигурация

В начале файла `mcp_sse_server.py` или `mcp_fastmcp_server.py`:

```python
WORDPRESS_URL = "https://your-wordpress-site.com/"
WORDPRESS_USERNAME = "your-username"
WORDPRESS_PASSWORD = "your-application-password"
```

**Важно:** 
- URL должен заканчиваться на `/`
- Используйте Application Password, не основной пароль
- Пользователь должен иметь права на создание/редактирование постов

## 🏗️ Архитектура

```
ChatGPT
  ↓ HTTPS/SSE
Cloudflare Tunnel (автоматический HTTPS)
  ↓ HTTP
MCP Server (localhost:8000)
  ├─ FastMCP (упрощенная версия)
  └─ SSE Server (полная версия)
  ↓ WordPress REST API (HTTPS + Basic Auth)
WordPress Site
```

## 🛠️ Доступные инструменты

### 1. **create_post** - Создать новый пост

**Параметры:**
- `title` (обязательно) - Заголовок поста
- `content` (обязательно) - Содержимое поста в HTML
- `excerpt` (опционально) - Краткое описание
- `status` (опционально) - Статус: "publish", "draft", "private" (по умолчанию "publish")

**Пример:**
```
Создай пост с заголовком "Привет мир" и содержимым "Это мой первый пост"
```

**Ответ:**
```json
{
  "success": true,
  "post_id": 123,
  "url": "https://your-site.com/hello-world",
  "message": "Post 'Привет мир' created successfully"
}
```

### 2. **update_post** - Обновить существующий пост

**Параметры:**
- `post_id` (обязательно) - ID поста
- `title` (опционально) - Новый заголовок
- `content` (опционально) - Новое содержимое
- `excerpt` (опционально) - Новое краткое описание

**Пример:**
```
Обнови пост 123, измени заголовок на "Обновлённый заголовок"
```

**Ответ:**
```json
{
  "success": true,
  "post_id": 123,
  "url": "https://your-site.com/updated-post",
  "message": "Post 123 updated successfully"
}
```

### 3. **get_posts** - Получить список постов

**Параметры:**
- `per_page` (опционально) - Количество постов на странице (1-100, по умолчанию 10)
- `page` (опционально) - Номер страницы (по умолчанию 1)

**Пример:**
```
Покажи последние 20 постов на моём WordPress
```

**Ответ:**
```json
{
  "success": true,
  "posts": [
    {
      "id": 123,
      "title": "Заголовок поста",
      "excerpt": "Краткое описание...",
      "url": "https://your-site.com/post-url",
      "status": "publish",
      "date": "2024-01-15T10:30:00"
    }
  ],
  "count": 20,
  "message": "Retrieved 20 posts"
}
```

### 4. **delete_post** - Удалить пост

**Параметры:**
- `post_id` (обязательно) - ID поста для удаления

**Пример:**
```
Удали пост с ID 789
```

**Ответ:**
```json
{
  "success": true,
  "post_id": 789,
  "message": "Post 789 deleted successfully"
}
```

## 📊 Управление сервером

### Проверка статуса (для версии с install.sh)

```bash
sudo systemctl status wordpress-mcp-server
```

### Просмотр логов

```bash
# Для systemd сервиса
sudo journalctl -u wordpress-mcp-server -f

# Для ручного запуска - просто смотрите в консоль
```

### Перезапуск

```bash
# Для systemd сервиса
sudo systemctl restart wordpress-mcp-server

# Для ручного запуска - Ctrl+C и запустите снова
```

### Остановка

```bash
# Для systemd сервиса
sudo systemctl stop wordpress-mcp-server

# Для ручного запуска - Ctrl+C
```

## 🔍 Тестирование

### Проверка здоровья сервера

```bash
curl http://localhost:8000/health
```

**Ожидаемый ответ:**
```json
{
  "status": "healthy",
  "service": "wordpress-mcp-sse-server"
}
```

### Информация о сервере

```bash
curl http://localhost:8000/
```

### Тестирование WordPress API напрямую

```bash
# Получить список постов
curl -u "username:password" \
  https://your-wordpress-site.com/wp-json/wp/v2/posts

# Создать пост
curl -X POST -u "username:password" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Post","content":"Test content","status":"draft"}' \
  https://your-wordpress-site.com/wp-json/wp/v2/posts
```

## 🌐 Подключение к ChatGPT

### Через Cloudflare Tunnel (для удаленного доступа):

1. Установите Cloudflare Tunnel:
```bash
wget https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared-linux-amd64
sudo mv cloudflared-linux-amd64 /usr/local/bin/cloudflared
```

2. Запустите туннель:
```bash
cloudflared tunnel --url http://localhost:8000
```

3. Скопируйте HTTPS URL (например: `https://random-words.trycloudflare.com`)

4. В ChatGPT:
   - Settings → Integrations → MCP Servers
   - Add Server
   - URL: `https://your-url.trycloudflare.com/sse`

### Локально (для разработки):

Используйте `http://localhost:8000/sse`

## 💡 Примеры использования в ChatGPT

После подключения к ChatGPT, просто попросите:

```
"Напиши статью про искусственный интеллект на 300 слов 
и опубликуй на моём WordPress сайте"
```

```
"Получи последние 5 постов с моего блога"
```

```
"Создай черновик поста о машинном обучении с заголовком 
'Введение в ML' и содержимым на 200 слов"
```

```
"Обнови пост номер 15, измени заголовок на 'Новый заголовок' 
и добавь параграф о нейронных сетях"
```

```
"Удали пост с ID 42"
```

ChatGPT автоматически:
1. Поймет вашу задачу
2. Сгенерирует контент (если нужно)
3. Вызовет нужный инструмент MCP
4. Отправит запрос к WordPress
5. Вернёт результат и ссылку

## 🐛 Решение проблем

### Сервер не запускается

**Проблема:** `ModuleNotFoundError: No module named 'mcp'`

**Решение:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Проблема:** `Address already in use: 8000`

**Решение:**
```bash
# Найти процесс на порту 8000
lsof -i :8000
# Или
netstat -tulpn | grep 8000

# Убить процесс
kill -9 <PID>
```

### WordPress API возвращает ошибки

**Проблема:** `HTTP error 401: Unauthorized`

**Решение:**
- Проверьте правильность username и password
- Убедитесь, что используете Application Password
- Проверьте права пользователя WordPress

**Проблема:** `HTTP error 403: Forbidden`

**Решение:**
- Проверьте, что REST API включен в WordPress
- Проверьте настройки безопасности (плагины типа Wordfence)
- Убедитесь, что у пользователя есть права на создание постов

**Проблема:** `HTTP error 404: Not Found`

**Решение:**
- Проверьте правильность `WORDPRESS_URL` (должен заканчиваться на `/`)
- Убедитесь, что WordPress установлен и доступен
- Проверьте, что REST API доступен: `curl https://your-site.com/wp-json/`

### ChatGPT не подключается

**Проблема:** "Connection refused" или "Timeout"

**Решение:**
- Убедитесь, что сервер запущен: `curl http://localhost:8000/health`
- Проверьте, что Cloudflare Tunnel работает
- Убедитесь, что используете правильный URL (заканчивается на `/sse`)
- Проверьте firewall и порты

**Проблема:** "Invalid MCP server"

**Решение:**
- Проверьте формат URL: должен быть `https://your-url.com/sse`
- Убедитесь, что сервер отдает правильный SSE поток
- Проверьте логи сервера на наличие ошибок

### Cloudflare Tunnel не работает

**Проблема:** Туннель сразу закрывается

**Решение:**
```bash
# Проверьте, что сервер работает
curl http://localhost:8000/health

# Перезапустите туннель
pkill cloudflared
cloudflared tunnel --url http://localhost:8000
```

## 📋 Требования

- **ОС:** Ubuntu 20.04+ (или любой Linux с systemd для автоматической установки)
- **Python:** 3.8+
- **WordPress:** 5.0+ с включенным REST API
- **Порты:** 8000 (должен быть доступен)
- **Права:** Пользователь WordPress с правами на создание/редактирование постов

## 📦 Зависимости

### Основные:
- `mcp` - Model Context Protocol SDK
- `httpx` - Async HTTP клиент для WordPress API
- `python-dotenv` - Управление переменными окружения (опционально)

### Для версии mcp_sse_server.py:
- `starlette` - ASGI фреймворк
- `uvicorn` - ASGI сервер

### Для версии mcp_fastmcp_server.py (рекомендуется):
- `fastmcp` - Упрощенный фреймворк для MCP серверов

## 📝 Структура проекта

```
wordpress-mcp-project/
├── mcp_sse_server.py          # Полная версия с SSE транспортом
├── mcp_fastmcp_server.py      # Упрощенная версия с FastMCP (рекомендуется)
├── requirements.txt           # Зависимости Python
├── install.sh                 # Автоматическая установка (для Ubuntu)
└── README.md                  # Эта документация
```

## 🔧 Расширенная настройка

### Использование .env файла

Создайте файл `.env`:

```env
WORDPRESS_URL=https://your-wordpress-site.com/
WORDPRESS_USERNAME=your-username
WORDPRESS_PASSWORD=your-application-password
```

Измените код для загрузки из .env:

```python
from dotenv import load_dotenv
import os

load_dotenv()

WORDPRESS_URL = os.getenv("WORDPRESS_URL")
WORDPRESS_USERNAME = os.getenv("WORDPRESS_USERNAME")
WORDPRESS_PASSWORD = os.getenv("WORDPRESS_PASSWORD")
```

### Настройка systemd сервиса вручную

```bash
sudo tee /etc/systemd/system/wordpress-mcp.service > /dev/null <<EOF
[Unit]
Description=WordPress MCP Server
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=/path/to/project
Environment=PATH=/path/to/project/venv/bin
ExecStart=/path/to/project/venv/bin/python mcp_fastmcp_server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable wordpress-mcp
sudo systemctl start wordpress-mcp
```

### Изменение порта

В `mcp_sse_server.py` измените:

```python
config = uvicorn.Config(
    app,
    host="0.0.0.0",
    port=8080,  # Измените на нужный порт
    log_level="info"
)
```

## 🔒 Безопасность

1. **Application Passwords:** ✅ Используйте Application Passwords вместо основного пароля
2. **HTTPS:** ✅ Cloudflare Tunnel автоматически обеспечивает HTTPS
3. **Firewall:** ✅ Скрипт установки настраивает UFW firewall
4. **Basic Auth:** ✅ WordPress REST API использует Basic Auth
5. **CORS:** ✅ Настроен правильный CORS для безопасности

### Дополнительные меры безопасности:

- Используйте отдельного пользователя WordPress только для API
- Ограничьте права пользователя (только posts)
- Используйте firewall для ограничения доступа к порту 8000
- Регулярно обновляйте зависимости
- Храните пароли в .env файле, не в коде

## 📚 Дополнительные ресурсы

- [MCP Protocol Documentation](https://modelcontextprotocol.io/)
- [WordPress REST API Handbook](https://developer.wordpress.org/rest-api/)
- [FastMCP Documentation](https://github.com/jlowin/fastmcp)
- [Cloudflare Tunnel Documentation](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/)

## 🤝 Поддержка

Если возникли проблемы:

1. ✅ Проверьте логи сервера
2. ✅ Убедитесь, что все требования выполнены
3. ✅ Проверьте конфигурацию WordPress
4. ✅ Убедитесь, что Cloudflare Tunnel работает
5. ✅ Проверьте WordPress REST API напрямую

## 📄 Лицензия

MIT License

## 🎉 Готово!

Теперь вы можете использовать ChatGPT для управления вашим WordPress сайтом! 🚀

**Рекомендуемый путь для начинающих:**
1. Используйте `mcp_fastmcp_server.py` (проще)
2. Настройте credentials
3. Запустите локально для тестирования
4. Используйте Cloudflare Tunnel для HTTPS
5. Подключите к ChatGPT
6. Начните создавать контент!

Удачи! 🎊
