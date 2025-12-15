# 🚀 START HERE - WordPress MCP Server

## 👋 Добро пожаловать!

Это **полный рабочий проект** для управления WordPress через ChatGPT с использованием MCP (Model Context Protocol).

---

## ⚡ Быстрый старт (5 минут)

### Шаг 1: Выберите версию

#### 🎯 **РЕКОМЕНДУЕТСЯ: FastMCP** (для начинающих)
```bash
# Используйте mcp_fastmcp_server.py
# Проще, быстрее, рекомендовано в документации MCP
```

#### 🔧 **Продвинутая: SSE Server** (для опытных)
```bash
# Используйте mcp_sse_server.py + install.sh
# Полный контроль, автоматическая установка
```

### Шаг 2: Установите зависимости

```bash
# Создайте виртуальное окружение
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Установите пакеты
pip install fastmcp httpx  # Для FastMCP версии
# ИЛИ
pip install -r requirements.txt  # Для полной версии
```

### Шаг 3: Настройте WordPress

1. Откройте WordPress → **Пользователи → Профиль**
2. Найдите **Application Passwords**
3. Создайте новый пароль с именем "MCP Server"
4. **СКОПИРУЙТЕ ПАРОЛЬ!**

### Шаг 4: Обновите конфигурацию

Откройте `mcp_fastmcp_server.py` (или `mcp_sse_server.py`):

```python
WORDPRESS_URL = "https://your-wordpress-site.com/"  # ← Ваш URL
WORDPRESS_USERNAME = "your-username"                 # ← Ваш username
WORDPRESS_PASSWORD = "abcd efgh ijkl mnop"          # ← Application Password
```

### Шаг 5: Запустите сервер

```bash
python mcp_fastmcp_server.py
```

Вы должны увидеть:
```
Starting server...
Server running on http://0.0.0.0:8000
```

### Шаг 6: Установите Cloudflare Tunnel (для HTTPS)

```bash
# Скачайте cloudflared
wget https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared-linux-amd64
sudo mv cloudflared-linux-amd64 /usr/local/bin/cloudflared

# Запустите туннель
cloudflared tunnel --url http://localhost:8000
```

**Скопируйте URL** вида: `https://random-words-1234.trycloudflare.com`

### Шаг 7: Подключите к ChatGPT

1. Откройте ChatGPT
2. **Settings → Integrations → MCP Servers**
3. **Add Server:**
   - Name: `WordPress MCP`
   - URL: `https://your-url.trycloudflare.com/sse`
4. Сохраните

### Шаг 8: Проверьте работу

Попросите ChatGPT:
```
Создай тестовый пост с заголовком "Hello World" и содержимым "This is a test"
```

Если ChatGPT создал пост - **ВСЁ РАБОТАЕТ!** 🎉

---

## 📚 Документация

### Основные файлы:

| Файл | Описание |
|------|----------|
| **QUICKSTART.md** | Быстрый старт с подробными инструкциями |
| **README.md** | Полная документация проекта |
| **MCP_COMPLIANCE.md** | Проверка соответствия MCP SDK |
| **CHANGELOG.md** | История изменений |
| **PROJECT_STRUCTURE.md** | Структура проекта |

### Файлы кода:

| Файл | Описание |
|------|----------|
| **mcp_fastmcp_server.py** | ⭐ Рекомендуемая версия (FastMCP) |
| **mcp_sse_server.py** | Продвинутая версия (SSE Transport) |
| **requirements.txt** | Python зависимости |
| **install.sh** | Автоматическая установка (Ubuntu) |

---

## 🛠️ Доступные инструменты

После подключения к ChatGPT, вы можете:

### 1. Создать пост
```
Напиши статью про AI на 300 слов и опубликуй на моём WordPress
```

### 2. Получить список постов
```
Покажи последние 10 постов на моём блоге
```

### 3. Обновить пост
```
Обнови пост 123, измени заголовок на "Новый заголовок"
```

### 4. Удалить пост
```
Удали пост с ID 456
```

---

## 🐛 Проблемы?

### Ошибка: ModuleNotFoundError
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Ошибка: 401 Unauthorized
- Проверьте username и password
- Используйте Application Password (не основной пароль!)

### Ошибка: Connection refused
- Убедитесь, что сервер запущен: `curl http://localhost:8000/health`
- Проверьте firewall и порты

### Ошибка: 404 Not Found
- Проверьте WORDPRESS_URL (должен заканчиваться на `/`)
- Проверьте доступность WordPress REST API

---

## 📖 Что читать дальше?

### Для начинающих:
1. ✅ Прочитайте **QUICKSTART.md**
2. ✅ Попробуйте создать пост через ChatGPT
3. ✅ Изучите **README.md** для деталей

### Для опытных:
1. ✅ Прочитайте **MCP_COMPLIANCE.md**
2. ✅ Изучите **PROJECT_STRUCTURE.md**
3. ✅ Попробуйте кастомизировать код

### Для production:
1. ✅ Используйте **install.sh** для автоматической установки
2. ✅ Настройте systemd сервис
3. ✅ Настройте постоянный Cloudflare Tunnel

---

## 🎯 Архитектура

```
ChatGPT
  ↓ HTTPS/SSE
Cloudflare Tunnel
  ↓ HTTP
MCP Server (Python)
  ├─ create_post
  ├─ update_post
  ├─ get_posts
  └─ delete_post
  ↓ HTTPS + Basic Auth
WordPress REST API
  ↓
WordPress Site
```

---

## ✅ Чеклист

- [ ] Выбрал версию (FastMCP или SSE)
- [ ] Установил зависимости
- [ ] Создал Application Password в WordPress
- [ ] Обновил конфигурацию в коде
- [ ] Запустил сервер локально
- [ ] Проверил health endpoint
- [ ] Установил Cloudflare Tunnel
- [ ] Получил HTTPS URL
- [ ] Подключил к ChatGPT
- [ ] Протестировал создание поста

---

## 🔐 Безопасность

- ✅ Используйте Application Passwords (не основной пароль)
- ✅ HTTPS через Cloudflare Tunnel
- ✅ Basic Auth для WordPress API
- ✅ Не храните пароли в git (используйте .env)

---

## 📊 Сравнение версий

| | FastMCP | SSE Server |
|---|---------|------------|
| **Сложность** | ⭐⭐ Простая | ⭐⭐⭐⭐ Сложная |
| **Код** | ~400 строк | ~600 строк |
| **Для новичков** | ✅ Идеально | ❌ Сложно |
| **Кастомизация** | ⚠️ Ограничена | ✅ Полная |
| **Production** | ✅ Вручную | ✅ С install.sh |
| **Документация MCP** | ✅ Рекомендовано | ✅ Следует |

---

## 🎉 Готово!

Теперь вы можете управлять WordPress через ChatGPT!

**Следующие шаги:**
1. Попробуйте создать пост
2. Изучите все 4 инструмента
3. Настройте автозапуск (systemd)
4. Добавьте свои инструменты

**Удачи! 🚀**

---

## 📞 Поддержка

Если что-то не работает:
1. Проверьте логи сервера
2. Прочитайте **README.md** → раздел "Решение проблем"
3. Проверьте **MCP_COMPLIANCE.md** для соответствия документации

---

## 📝 Лицензия

MIT License - используйте свободно!

---

**Проект полностью готов к использованию и следует официальной документации MCP Python SDK! ✅**

