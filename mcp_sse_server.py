#!/usr/bin/env python3
"""
WordPress MCP SSE Server for OpenAI and ChatGPT
Следует официальной документации MCP Python SDK
"""

import asyncio
import json
import logging
from typing import Optional, Dict, Any, Sequence

import httpx
from mcp.server import Server
from mcp.server.sse import SseServerTransport
from mcp.types import Tool, TextContent
from starlette.applications import Starlette
from starlette.routing import Route, Mount
from starlette.requests import Request
from starlette.responses import Response, JSONResponse

# ======================
# КОНФИГУРАЦИЯ
# ======================
# ВАЖНО: Измените эти значения на свои!
WORDPRESS_URL = "https://your-wordpress-site.com/"
WORDPRESS_USERNAME = "your-username"
WORDPRESS_PASSWORD = "your-password"

# ======================
# ЛОГИРОВАНИЕ
# ======================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ======================
# WordPress API Client
# ======================
class WordPressMCP:
    """Клиент для работы с WordPress REST API"""
    
    def __init__(self, base_url: str, username: str, password: str):
        self.base_url = base_url.rstrip('/')
        self.api_base = f"{self.base_url}/wp-json/wp/v2"
        
        # Создаем async HTTP клиент с Basic Auth
        self.client = httpx.AsyncClient(
            auth=(username, password),
            timeout=30.0,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
        )
        logger.info(f"WordPress MCP initialized for {self.base_url}")
    
    async def create_post(
        self,
        title: str,
        content: str,
        excerpt: str = "",
        status: str = "publish"
    ) -> Dict[str, Any]:
        """Создать новый WordPress пост"""
        try:
            logger.info(f"Creating post: {title[:50]}...")
            
            data = {
                "title": title,
                "content": content,
                "excerpt": excerpt,
                "status": status
            }
            
            response = await self.client.post(
                f"{self.api_base}/posts",
                json=data
            )
            response.raise_for_status()
            
            post_data = response.json()
            post_id = post_data.get("id")
            post_url = post_data.get("link", "")
            
            logger.info(f"Post created successfully: ID={post_id}, URL={post_url}")
            
            return {
                "success": True,
                "post_id": post_id,
                "url": post_url,
                "message": f"Post '{title}' created successfully"
            }
            
        except httpx.HTTPStatusError as e:
            error_msg = f"HTTP error {e.response.status_code}: {e.response.text}"
            logger.error(f"Failed to create post: {error_msg}")
            return {
                "success": False,
                "message": error_msg
            }
        except Exception as e:
            error_msg = f"Error creating post: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "message": error_msg
            }
    
    async def update_post(
        self,
        post_id: int,
        title: Optional[str] = None,
        content: Optional[str] = None,
        excerpt: Optional[str] = None
    ) -> Dict[str, Any]:
        """Обновить существующий WordPress пост"""
        try:
            logger.info(f"Updating post ID: {post_id}")
            
            data = {}
            if title is not None:
                data["title"] = title
            if content is not None:
                data["content"] = content
            if excerpt is not None:
                data["excerpt"] = excerpt
            
            if not data:
                return {
                    "success": False,
                    "message": "No fields to update"
                }
            
            response = await self.client.post(
                f"{self.api_base}/posts/{post_id}",
                json=data
            )
            response.raise_for_status()
            
            post_data = response.json()
            post_url = post_data.get("link", "")
            
            logger.info(f"Post updated successfully: ID={post_id}, URL={post_url}")
            
            return {
                "success": True,
                "post_id": post_id,
                "url": post_url,
                "message": f"Post {post_id} updated successfully"
            }
            
        except httpx.HTTPStatusError as e:
            error_msg = f"HTTP error {e.response.status_code}: {e.response.text}"
            logger.error(f"Failed to update post: {error_msg}")
            return {
                "success": False,
                "message": error_msg
            }
        except Exception as e:
            error_msg = f"Error updating post: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "message": error_msg
            }
    
    async def get_posts(
        self,
        per_page: int = 10,
        page: int = 1
    ) -> Dict[str, Any]:
        """Получить список WordPress постов"""
        try:
            logger.info(f"Getting posts: per_page={per_page}, page={page}")
            
            # Ограничиваем per_page
            per_page = min(max(1, per_page), 100)
            page = max(1, page)
            
            response = await self.client.get(
                f"{self.api_base}/posts",
                params={
                    "per_page": per_page,
                    "page": page
                }
            )
            response.raise_for_status()
            
            posts_data = response.json()
            
            # Форматируем данные постов
            posts = []
            for post in posts_data:
                posts.append({
                    "id": post.get("id"),
                    "title": post.get("title", {}).get("rendered", ""),
                    "excerpt": post.get("excerpt", {}).get("rendered", ""),
                    "url": post.get("link", ""),
                    "status": post.get("status", ""),
                    "date": post.get("date", "")
                })
            
            logger.info(f"Retrieved {len(posts)} posts")
            
            return {
                "success": True,
                "posts": posts,
                "count": len(posts),
                "message": f"Retrieved {len(posts)} posts"
            }
            
        except httpx.HTTPStatusError as e:
            error_msg = f"HTTP error {e.response.status_code}: {e.response.text}"
            logger.error(f"Failed to get posts: {error_msg}")
            return {
                "success": False,
                "posts": [],
                "count": 0,
                "message": error_msg
            }
        except Exception as e:
            error_msg = f"Error getting posts: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "posts": [],
                "count": 0,
                "message": error_msg
            }
    
    async def delete_post(self, post_id: int) -> Dict[str, Any]:
        """Удалить WordPress пост"""
        try:
            logger.info(f"Deleting post ID: {post_id}")
            
            response = await self.client.delete(
                f"{self.api_base}/posts/{post_id}",
                params={"force": True}  # Удаляем навсегда, не в корзину
            )
            response.raise_for_status()
            
            logger.info(f"Post deleted successfully: ID={post_id}")
            
            return {
                "success": True,
                "post_id": post_id,
                "message": f"Post {post_id} deleted successfully"
            }
            
        except httpx.HTTPStatusError as e:
            error_msg = f"HTTP error {e.response.status_code}: {e.response.text}"
            logger.error(f"Failed to delete post: {error_msg}")
            return {
                "success": False,
                "message": error_msg
            }
        except Exception as e:
            error_msg = f"Error deleting post: {str(e)}"
            logger.error(error_msg)
            return {
                "success": False,
                "message": error_msg
            }
    
    async def close(self):
        """Закрыть HTTP клиент"""
        await self.client.aclose()
        logger.info("WordPress MCP client closed")

# ======================
# MCP Server Setup
# ======================
wp_client: Optional[WordPressMCP] = None

# Создаем MCP сервер
mcp_server = Server("wordpress-mcp-server")

@mcp_server.list_tools()
async def list_tools() -> Sequence[Tool]:
    """Список доступных инструментов"""
    return [
        Tool(
            name="create_post",
            description="Create a new WordPress post on your site",
            inputSchema={
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Post title"
                    },
                    "content": {
                        "type": "string",
                        "description": "Post content in HTML"
                    },
                    "excerpt": {
                        "type": "string",
                        "description": "Post excerpt (optional)",
                        "default": ""
                    },
                    "status": {
                        "type": "string",
                        "enum": ["publish", "draft", "private"],
                        "description": "Post status",
                        "default": "publish"
                    }
                },
                "required": ["title", "content"]
            }
        ),
        Tool(
            name="update_post",
            description="Update an existing WordPress post",
            inputSchema={
                "type": "object",
                "properties": {
                    "post_id": {
                        "type": "integer",
                        "description": "Post ID to update"
                    },
                    "title": {
                        "type": "string",
                        "description": "New post title (optional)"
                    },
                    "content": {
                        "type": "string",
                        "description": "New post content in HTML (optional)"
                    },
                    "excerpt": {
                        "type": "string",
                        "description": "New post excerpt (optional)"
                    }
                },
                "required": ["post_id"]
            }
        ),
        Tool(
            name="get_posts",
            description="Get list of WordPress posts",
            inputSchema={
                "type": "object",
                "properties": {
                    "per_page": {
                        "type": "integer",
                        "description": "Number of posts to retrieve (1-100)",
                        "default": 10,
                        "minimum": 1,
                        "maximum": 100
                    },
                    "page": {
                        "type": "integer",
                        "description": "Page number for pagination",
                        "default": 1,
                        "minimum": 1
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="delete_post",
            description="Delete a WordPress post",
            inputSchema={
                "type": "object",
                "properties": {
                    "post_id": {
                        "type": "integer",
                        "description": "Post ID to delete"
                    }
                },
                "required": ["post_id"]
            }
        )
    ]

@mcp_server.call_tool()
async def call_tool(name: str, arguments: Dict[str, Any]) -> Sequence[TextContent]:
    """Обработка вызовов инструментов"""
    global wp_client
    
    logger.info(f"Tool called: {name} with arguments: {arguments}")
    
    if wp_client is None:
        error_result = {"success": False, "message": "WordPress client not initialized"}
        return [TextContent(type="text", text=json.dumps(error_result, ensure_ascii=False))]
    
    try:
        if name == "create_post":
            result = await wp_client.create_post(
                title=arguments["title"],
                content=arguments["content"],
                excerpt=arguments.get("excerpt", ""),
                status=arguments.get("status", "publish")
            )
        elif name == "update_post":
            result = await wp_client.update_post(
                post_id=arguments["post_id"],
                title=arguments.get("title"),
                content=arguments.get("content"),
                excerpt=arguments.get("excerpt")
            )
        elif name == "get_posts":
            result = await wp_client.get_posts(
                per_page=arguments.get("per_page", 10),
                page=arguments.get("page", 1)
            )
        elif name == "delete_post":
            result = await wp_client.delete_post(
                post_id=arguments["post_id"]
            )
        else:
            result = {"success": False, "message": f"Unknown tool: {name}"}
        
        return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False))]
        
    except Exception as e:
        error_result = {"success": False, "message": f"Error: {str(e)}"}
        logger.error(f"Tool execution error: {str(e)}")
        return [TextContent(type="text", text=json.dumps(error_result, ensure_ascii=False))]

# ======================
# Starlette Handlers
# ======================

async def handle_sse(request: Request):
    """SSE endpoint - использует встроенный SSE транспорт MCP"""
    global wp_client
    
    logger.info("New SSE connection")
    
    # Инициализируем WordPress клиент если нужно
    if wp_client is None:
        wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    # Создаем SSE транспорт
    sse = SseServerTransport("/messages")
    
    async with sse.connect_sse(
        request.scope,
        request.receive,
        request._send
    ) as streams:
        await mcp_server.run(
            streams[0],
            streams[1],
            mcp_server.create_initialization_options()
        )
    
    return Response()

async def handle_messages(request: Request):
    """POST endpoint для сообщений MCP"""
    global wp_client
    
    logger.info("Messages endpoint called")
    
    # Инициализируем WordPress клиент если нужно
    if wp_client is None:
        wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    # Создаем SSE транспорт
    sse = SseServerTransport("/messages")
    
    async with sse.connect_post(
        request.scope,
        request.receive,
        request._send
    ) as streams:
        await mcp_server.run(
            streams[0],
            streams[1],
            mcp_server.create_initialization_options()
        )
    
    return Response()

async def handle_health(request: Request):
    """Health check endpoint"""
    return JSONResponse({
        "status": "healthy",
        "service": "wordpress-mcp-sse-server"
    })

async def handle_root(request: Request):
    """Информация о сервере"""
    return JSONResponse({
        "name": "WordPress MCP SSE Server",
        "version": "1.0.0",
        "protocol": "MCP over SSE",
        "description": "Управление WordPress через ChatGPT с использованием MCP протокола",
        "endpoints": {
            "health": "/health",
            "sse": "/sse",
            "messages": "/messages"
        },
        "tools": [
            {
                "name": "create_post",
                "description": "Create a new WordPress post"
            },
            {
                "name": "update_post",
                "description": "Update an existing WordPress post"
            },
            {
                "name": "get_posts",
                "description": "Get list of WordPress posts"
            },
            {
                "name": "delete_post",
                "description": "Delete a WordPress post"
            }
        ],
        "wordpress_url": WORDPRESS_URL
    })

# ======================
# Starlette Application
# ======================
app = Starlette(
    routes=[
        Route("/", handle_root),
        Route("/health", handle_health),
        Route("/sse", handle_sse),
        Route("/messages", handle_messages, methods=["POST"]),
    ]
)

# ======================
# Main
# ======================
async def main():
    """Главная функция для запуска сервера"""
    global wp_client
    
    logger.info("="*50)
    logger.info("WordPress MCP SSE Server")
    logger.info("="*50)
    logger.info(f"WordPress URL: {WORDPRESS_URL}")
    logger.info(f"Username: {WORDPRESS_USERNAME}")
    logger.info("Starting server on http://0.0.0.0:8000")
    logger.info("="*50)
    
    # Инициализируем WordPress клиент
    wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    try:
        # Запускаем Uvicorn сервер
        import uvicorn
        config = uvicorn.Config(
            app,
            host="0.0.0.0",
            port=8000,
            log_level="info"
        )
        server = uvicorn.Server(config)
        await server.serve()
    finally:
        # Закрываем WordPress клиент при завершении
        if wp_client:
            await wp_client.close()
            logger.info("WordPress client closed")

if __name__ == "__main__":
    asyncio.run(main())
