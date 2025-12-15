# 📑 INDEX - WordPress MCP Server

## Полный список файлов проекта

---

## 🎯 С ЧЕГО НАЧАТЬ

### 👉 **START_HERE.md**
**Начните здесь!** Краткий обзор и быстрый старт за 5 минут.

---

## 📚 ДОКУМЕНТАЦИЯ

### 1. **QUICKSTART.md**
Быстрый старт с пошаговыми инструкциями.
- Выбор версии (FastMCP vs SSE)
- Настройка WordPress
- Запуск и подключение к ChatGPT
- Проверка работы
- Решение типичных проблем

### 2. **README.md**
Полная документация проекта (800+ строк).
- Описание проекта
- Две версии сервера
- Настройка WordPress (Application Password)
- Архитектура системы
- Документация по 4 инструментам
- Управление сервером (systemd)
- Тестирование
- Решение проблем
- Безопасность
- Примеры использования

### 3. **MCP_COMPLIANCE.md**
Проверка соответствия официальной документации MCP Python SDK.
- Проверка импортов
- Проверка структуры сервера
- Проверка инструментов
- Проверка транспортов
- Проверка типов данных
- Итоговая таблица соответствия
- Финальная оценка: ✅ 100%

### 4. **CHANGELOG.md**
История изменений и исправлений.
- Что было неправильно в первой версии
- Что исправлено согласно документации
- Обновленные зависимости
- Сравнение архитектур
- Ключевые изменения в коде

### 5. **PROJECT_STRUCTURE.md**
Структура проекта и описание всех файлов.
- Описание каждого файла
- WordPress API Client
- Инструменты MCP
- Workflow использования
- Сравнение версий
- Рекомендации
- Конфигурация
- Безопасность

### 6. **INDEX.md**
Этот файл - полный список всех файлов проекта.

---

## 💻 КОД СЕРВЕРОВ

### 7. **mcp_fastmcp_server.py** ⭐ РЕКОМЕНДУЕТСЯ
**Упрощенная версия с FastMCP**
- ~400 строк кода
- Простой и понятный
- Автоматическая настройка
- Рекомендовано в документации MCP
- Идеально для начинающих

**Использует:**
- `fastmcp` - упрощенный MCP фреймворк
- `httpx` - для WordPress API
- Декораторы `@mcp.tool()`

**Запуск:**
```bash
python mcp_fastmcp_server.py
```

### 8. **mcp_sse_server.py**
**Полная версия с SSE транспортом**
- ~600 строк кода
- Полный контроль
- Кастомизация
- Production-ready

**Использует:**
- `mcp.server.Server` - MCP сервер
- `mcp.server.sse.SseServerTransport` - SSE транспорт
- `starlette` - ASGI фреймворк
- `uvicorn` - ASGI сервер

**Endpoints:**
- `GET /` - информация
- `GET /health` - health check
- `GET /sse` - SSE endpoint
- `POST /messages` - POST endpoint

**Запуск:**
```bash
python mcp_sse_server.py
```

---

## 📦 ЗАВИСИМОСТИ И УСТАНОВКА

### 9. **requirements.txt**
Python зависимости для обеих версий.

**Содержит:**
```txt
mcp>=1.0.0                      # MCP SDK
starlette>=0.27.0               # Для SSE версии
uvicorn[standard]>=0.24.0       # ASGI сервер
fastmcp>=0.1.0                  # Для FastMCP версии
httpx>=0.25.0                   # HTTP клиент
python-dotenv>=1.0.0            # .env файлы
```

**Установка:**
```bash
pip install -r requirements.txt
```

### 10. **install.sh**
Автоматическая установка на Ubuntu/Linux (13 шагов).

**Что делает:**
1. Обновляет систему
2. Устанавливает зависимости
3. Создает директорию проекта
4. Создает виртуальное окружение
5. Устанавливает Python пакеты
6. Настраивает credentials
7. Создает systemd сервис
8. Запускает MCP сервер
9. Настраивает firewall
10. Проверяет статус
11. Тестирует endpoints
12. Устанавливает Cloudflare Tunnel
13. Выдает HTTPS URL

**Использование:**
```bash
chmod +x install.sh
sudo ./install.sh
```

---

## 🛠️ ИНСТРУМЕНТЫ MCP

Оба сервера предоставляют 4 инструмента:

### 1. create_post
Создать новый WordPress пост.

**Параметры:**
- `title` (обязательно) - заголовок
- `content` (обязательно) - содержимое HTML
- `excerpt` (опционально) - краткое описание
- `status` (опционально) - publish/draft/private

**Пример:**
```
Создай пост "Hello World" с содержимым "Test"
```

### 2. update_post
Обновить существующий пост.

**Параметры:**
- `post_id` (обязательно) - ID поста
- `title` (опционально) - новый заголовок
- `content` (опционально) - новое содержимое
- `excerpt` (опционально) - новое описание

**Пример:**
```
Обнови пост 123, измени заголовок
```

### 3. get_posts
Получить список постов.

**Параметры:**
- `per_page` (опционально) - количество (1-100)
- `page` (опционально) - номер страницы

**Пример:**
```
Покажи последние 20 постов
```

### 4. delete_post
Удалить пост.

**Параметры:**
- `post_id` (обязательно) - ID поста

**Пример:**
```
Удали пост 456
```

---

## 🏗️ АРХИТЕКТУРА

```
ChatGPT (MCP Client)
  ↓
  HTTPS/SSE
  ↓
Cloudflare Tunnel
  ↓
  HTTP (localhost:8000)
  ↓
MCP Server
  ├─ mcp_fastmcp_server.py (FastMCP)
  └─ mcp_sse_server.py (SSE Transport)
  ↓
  WordPress API Client (httpx)
  ↓
  HTTPS + Basic Auth
  ↓
WordPress REST API
  ↓
WordPress Site
```

---

## 📊 СРАВНЕНИЕ ВЕРСИЙ

| Характеристика | mcp_fastmcp_server.py | mcp_sse_server.py |
|----------------|----------------------|-------------------|
| **Сложность** | ⭐⭐ Простая | ⭐⭐⭐⭐ Сложная |
| **Строк кода** | ~400 | ~600 |
| **Для новичков** | ✅ Идеально | ❌ Сложно |
| **Кастомизация** | ⚠️ Ограничена | ✅ Полная |
| **Production** | ✅ Вручную | ✅ С install.sh |
| **Документация MCP** | ✅ Рекомендовано | ✅ Следует |
| **Автоматическая настройка** | ✅ Да | ❌ Вручную |
| **Endpoints** | Автоматически | Вручную |
| **JSON-RPC** | Автоматически | Через SDK |

---

## 🎯 РЕКОМЕНДАЦИИ

### Для начинающих:
👉 **mcp_fastmcp_server.py**
- Проще
- Быстрее
- Меньше кода
- Рекомендовано в документации

### Для опытных:
👉 **mcp_sse_server.py**
- Полный контроль
- Кастомизация
- Понимание внутренней работы

### Для production:
👉 **install.sh + mcp_sse_server.py**
- Автоматическая установка
- Systemd сервис
- Логирование
- Cloudflare Tunnel

---

## 🚀 БЫСТРЫЙ СТАРТ

### Вариант A: FastMCP (5 минут)

```bash
# 1. Установка
python3 -m venv venv
source venv/bin/activate
pip install fastmcp httpx

# 2. Настройка
nano mcp_fastmcp_server.py
# Измените WORDPRESS_URL, USERNAME, PASSWORD

# 3. Запуск
python mcp_fastmcp_server.py
```

### Вариант B: Автоматическая установка

```bash
# 1. Скопируйте файлы на Ubuntu сервер
# 2. Настройте credentials в mcp_sse_server.py
# 3. Запустите
chmod +x install.sh
sudo ./install.sh
```

---

## 📝 КОНФИГУРАЦИЯ

В начале обоих файлов серверов:

```python
WORDPRESS_URL = "https://your-wordpress-site.com/"
WORDPRESS_USERNAME = "your-username"
WORDPRESS_PASSWORD = "your-application-password"
```

**Важно:**
- URL должен заканчиваться на `/`
- Используйте Application Password из WordPress
- Пользователь должен иметь права на создание постов

---

## 🔐 БЕЗОПАСНОСТЬ

- ✅ Application Passwords (не основной пароль)
- ✅ HTTPS через Cloudflare Tunnel
- ✅ Basic Auth для WordPress API
- ✅ UFW Firewall (через install.sh)
- ✅ Systemd сервис (изолированный процесс)
- ✅ .env файлы (не хранить пароли в коде)

---

## 🐛 РЕШЕНИЕ ПРОБЛЕМ

### ModuleNotFoundError
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### 401 Unauthorized
- Проверьте username и password
- Используйте Application Password
- Проверьте права пользователя WordPress

### 404 Not Found
- Проверьте WORDPRESS_URL (должен заканчиваться на `/`)
- Проверьте доступность WordPress
- Проверьте REST API: `curl https://your-site.com/wp-json/`

### Connection refused
- Убедитесь, что сервер запущен
- Проверьте порт 8000
- Проверьте firewall

---

## 📚 ПОРЯДОК ЧТЕНИЯ

### Для новичков:
1. **START_HERE.md** - начните здесь
2. **QUICKSTART.md** - быстрый старт
3. **README.md** - полная документация
4. **mcp_fastmcp_server.py** - изучите код

### Для опытных:
1. **MCP_COMPLIANCE.md** - соответствие документации
2. **PROJECT_STRUCTURE.md** - структура проекта
3. **CHANGELOG.md** - история изменений
4. **mcp_sse_server.py** - изучите код

### Для production:
1. **install.sh** - автоматическая установка
2. **README.md** → раздел "Управление сервером"
3. **README.md** → раздел "Безопасность"

---

## ✅ ЧЕКЛИСТ

- [ ] Прочитал START_HERE.md
- [ ] Выбрал версию (FastMCP или SSE)
- [ ] Установил зависимости
- [ ] Создал Application Password
- [ ] Настроил конфигурацию
- [ ] Запустил сервер локально
- [ ] Проверил health endpoint
- [ ] Установил Cloudflare Tunnel
- [ ] Получил HTTPS URL
- [ ] Подключил к ChatGPT
- [ ] Протестировал создание поста
- [ ] Прочитал полную документацию
- [ ] Настроил systemd (опционально)

---

## 🎉 ИТОГО

**Проект включает:**
- ✅ 2 версии MCP сервера (FastMCP и SSE)
- ✅ 6 файлов документации
- ✅ 4 инструмента для WordPress
- ✅ Автоматическая установка (install.sh)
- ✅ 100% соответствие MCP SDK
- ✅ Production-ready
- ✅ Полная документация
- ✅ Примеры использования
- ✅ Решение проблем

**Всего файлов:** 10

**Всего строк кода:** ~1000+

**Всего строк документации:** ~3000+

---

## 📞 ПОДДЕРЖКА

Если что-то не работает:
1. Проверьте логи сервера
2. Прочитайте README.md → "Решение проблем"
3. Проверьте MCP_COMPLIANCE.md
4. Проверьте PROJECT_STRUCTURE.md

---

## 📄 ЛИЦЕНЗИЯ

MIT License - используйте свободно!

---

**Проект полностью готов к использованию! 🚀**

**Начните с START_HERE.md и следуйте инструкциям!**

