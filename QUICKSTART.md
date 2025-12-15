# 🚀 Быстрый старт - WordPress MCP Server

## Выбор версии

### ✅ Рекомендуется: FastMCP версия (`mcp_fastmcp_server.py`)

**Используйте если:**
- 👶 Вы начинающий
- ⚡ Хотите быстро начать
- 🎯 Нужна простая настройка
- 📚 Следуете официальной документации MCP

**Установка:**
```bash
# 1. Создайте директорию
mkdir -p ~/wordpress-mcp
cd ~/wordpress-mcp

# 2. Создайте виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# 3. Установите зависимости
pip install fastmcp httpx

# 4. Скопируйте mcp_fastmcp_server.py

# 5. Настройте credentials
nano mcp_fastmcp_server.py
# Измените:
# WORDPRESS_URL = "https://your-site.com/"
# WORDPRESS_USERNAME = "your-username"
# WORDPRESS_PASSWORD = "your-app-password"

# 6. Запустите
python mcp_fastmcp_server.py
```

### 🔧 Продвинутая: SSE версия (`mcp_sse_server.py`)

**Используйте если:**
- 🎓 Вы опытный разработчик
- 🔧 Нужен полный контроль
- 🏢 Требуется кастомизация
- 📦 Нужна автоматическая установка на сервер

**Установка:**
```bash
# Автоматическая установка
chmod +x install.sh
sudo ./install.sh
```

## 📝 Настройка WordPress

### Шаг 1: Создайте Application Password

1. Откройте WordPress админку
2. **Пользователи → Профиль**
3. Прокрутите до **Application Passwords**
4. Введите имя: `MCP Server`
5. Нажмите **Add New**
6. **СКОПИРУЙТЕ ПАРОЛЬ!** (показывается один раз)

### Шаг 2: Проверьте REST API

```bash
curl https://your-wordpress-site.com/wp-json/wp/v2/posts
```

Должен вернуть JSON с постами.

### Шаг 3: Обновите конфигурацию

В файле сервера измените:

```python
WORDPRESS_URL = "https://your-wordpress-site.com/"  # С "/" в конце!
WORDPRESS_USERNAME = "your-username"
WORDPRESS_PASSWORD = "abcd efgh ijkl mnop qrst uvwx"  # Application Password
```

## 🌐 Запуск и подключение

### Локальный тест

```bash
# Запустите сервер
python mcp_fastmcp_server.py
# Или
python mcp_sse_server.py

# В другом терминале проверьте
curl http://localhost:8000/health
```

### Cloudflare Tunnel (для ChatGPT)

```bash
# Установите cloudflared
wget https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared-linux-amd64
sudo mv cloudflared-linux-amd64 /usr/local/bin/cloudflared

# Запустите туннель
cloudflared tunnel --url http://localhost:8000
```

**Скопируйте URL** вида: `https://random-words-1234.trycloudflare.com`

### Подключение к ChatGPT

1. Откройте ChatGPT
2. Settings → Integrations/MCP Servers
3. Add Server:
   - **Name:** WordPress MCP
   - **URL:** `https://your-tunnel-url.trycloudflare.com/sse`
4. Сохраните

## ✅ Проверка работы

Попросите ChatGPT:

```
Создай тестовый черновик поста с заголовком "Test" и содержимым "Hello World"
```

Если ChatGPT создал пост и вернул ID и URL - **всё работает!** 🎉

## 🐛 Быстрое решение проблем

### Ошибка: ModuleNotFoundError

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Ошибка: 401 Unauthorized

- ✅ Проверьте username и password
- ✅ Используйте Application Password
- ✅ Проверьте права пользователя

### Ошибка: 404 Not Found

- ✅ Проверьте WORDPRESS_URL (должен заканчиваться на `/`)
- ✅ Проверьте доступность WordPress
- ✅ Проверьте REST API: `curl https://your-site.com/wp-json/`

### Ошибка: Connection refused

- ✅ Убедитесь, что сервер запущен
- ✅ Проверьте порт 8000
- ✅ Проверьте firewall

## 📚 Что дальше?

1. ✅ Прочитайте полную документацию в `README.md`
2. ✅ Изучите доступные инструменты
3. ✅ Попробуйте разные команды в ChatGPT
4. ✅ Настройте автозапуск (systemd)
5. ✅ Добавьте .env для безопасности

## 🎯 Типичные задачи в ChatGPT

```
"Напиши статью про AI на 300 слов и опубликуй"

"Получи последние 10 постов"

"Обнови пост 15, измени заголовок"

"Создай черновик о машинном обучении"

"Удали пост 42"
```

---

**Удачи! 🚀**

Если что-то не работает - смотрите `README.md` или логи сервера.

