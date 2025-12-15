# 🚀 WordPress MCP Server для ChatGPT

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![MCP](https://img.shields.io/badge/MCP-SDK-green.svg)](https://modelcontextprotocol.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-andreynamaste-black.svg)](https://github.com/andreynamaste)

> Управляйте WordPress постами через ChatGPT используя Model Context Protocol (MCP)

## ✨ Возможности

- 📝 **Создание постов** - ChatGPT может создавать посты на вашем WordPress
- ✏️ **Обновление постов** - Редактирование существующих постов
- 📊 **Получение постов** - Просмотр списка постов
- 🗑️ **Удаление постов** - Удаление ненужных постов
- 🤖 **100% автоматизация** - Все через ChatGPT, без кода

## 🎯 Быстрый старт

### 1. Установка

```bash
git clone https://github.com/andreynamaste/MSP-VIDEO.git
cd MSP-VIDEO
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install fastmcp httpx
```

### 2. Настройка

Откройте `mcp_fastmcp_server.py` и измените:

```python
WORDPRESS_URL = "https://your-wordpress-site.com/"
WORDPRESS_USERNAME = "your-username"
WORDPRESS_PASSWORD = "your-application-password"
```

### 3. Запуск

```bash
python mcp_fastmcp_server.py
```

### 4. Cloudflare Tunnel (для HTTPS)

```bash
cloudflared tunnel --url http://localhost:8000
```

### 5. Подключение к ChatGPT

- URL: `https://your-url.trycloudflare.com/sse`

## 📚 Документация

- 🚀 [**START_HERE.md**](START_HERE.md) - Начните здесь!
- ⚡ [**QUICKSTART.md**](QUICKSTART.md) - Быстрый старт
- 📖 [**README.md**](README.md) - Полная документация
- ✅ [**MCP_COMPLIANCE.md**](MCP_COMPLIANCE.md) - Соответствие MCP SDK

## 🛠️ Две версии на выбор

### ⭐ FastMCP (Рекомендуется)

`mcp_fastmcp_server.py` - Упрощенная версия
- ✅ Простая и понятная
- ✅ Быстрая разработка
- ✅ Рекомендована в документации MCP

### 🔧 SSE Server (Продвинутая)

`mcp_sse_server.py` - Полная версия
- ✅ Полный контроль
- ✅ Production-ready
- ✅ Автоматическая установка (install.sh)

## 🎬 Пример использования

После подключения к ChatGPT:

```
"Напиши статью про AI на 300 слов и опубликуй на моём WordPress"

"Получи последние 10 постов"

"Обнови пост 123, измени заголовок"

"Удали пост 456"
```

## 🏗️ Архитектура

```
ChatGPT → HTTPS/SSE → Cloudflare Tunnel → MCP Server → WordPress API
```

## 📦 Требования

- Python 3.8+
- WordPress 5.0+ с REST API
- ChatGPT Plus (для MCP интеграции)

## 🤝 Автор

**Andrey Namaste**
- GitHub: [@andreynamaste](https://github.com/andreynamaste)
- Репозиторий: [MSP-VIDEO](https://github.com/andreynamaste/MSP-VIDEO)

## 📄 Лицензия

MIT License - используйте свободно!

## ⭐ Поддержите проект

Если проект вам помог - поставьте звезду! ⭐

---

**Проект следует официальной документации MCP Python SDK** ✅

