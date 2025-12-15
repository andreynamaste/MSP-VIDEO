#!/usr/bin/env python3
"""
WordPress MCP Server using FastMCP
Упрощенная версия согласно документации MCP SDK
"""

import logging
from typing import Optional, Dict, Any

import httpx
from fastmcp import FastMCP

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
                params={"force": True}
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
# FastMCP Server
# ======================

# Создаем FastMCP сервер
mcp = FastMCP("WordPress MCP Server")

# Инициализируем WordPress клиент
wp_client: Optional[WordPressMCP] = None

@mcp.tool()
async def create_post(
    title: str,
    content: str,
    excerpt: str = "",
    status: str = "publish"
) -> str:
    """
    Create a new WordPress post on your site
    
    Args:
        title: Post title
        content: Post content in HTML
        excerpt: Post excerpt (optional)
        status: Post status - publish, draft, or private (default: publish)
    """
    global wp_client
    
    if wp_client is None:
        wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    result = await wp_client.create_post(title, content, excerpt, status)
    
    import json
    return json.dumps(result, ensure_ascii=False)

@mcp.tool()
async def update_post(
    post_id: int,
    title: Optional[str] = None,
    content: Optional[str] = None,
    excerpt: Optional[str] = None
) -> str:
    """
    Update an existing WordPress post
    
    Args:
        post_id: Post ID to update
        title: New post title (optional)
        content: New post content in HTML (optional)
        excerpt: New post excerpt (optional)
    """
    global wp_client
    
    if wp_client is None:
        wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    result = await wp_client.update_post(post_id, title, content, excerpt)
    
    import json
    return json.dumps(result, ensure_ascii=False)

@mcp.tool()
async def get_posts(
    per_page: int = 10,
    page: int = 1
) -> str:
    """
    Get list of WordPress posts
    
    Args:
        per_page: Number of posts to retrieve (1-100, default: 10)
        page: Page number for pagination (default: 1)
    """
    global wp_client
    
    if wp_client is None:
        wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    result = await wp_client.get_posts(per_page, page)
    
    import json
    return json.dumps(result, ensure_ascii=False)

@mcp.tool()
async def delete_post(post_id: int) -> str:
    """
    Delete a WordPress post
    
    Args:
        post_id: Post ID to delete
    """
    global wp_client
    
    if wp_client is None:
        wp_client = WordPressMCP(WORDPRESS_URL, WORDPRESS_USERNAME, WORDPRESS_PASSWORD)
    
    result = await wp_client.delete_post(post_id)
    
    import json
    return json.dumps(result, ensure_ascii=False)

# ======================
# Main
# ======================
if __name__ == "__main__":
    logger.info("="*50)
    logger.info("WordPress MCP Server (FastMCP)")
    logger.info("="*50)
    logger.info(f"WordPress URL: {WORDPRESS_URL}")
    logger.info(f"Username: {WORDPRESS_USERNAME}")
    logger.info("Starting server...")
    logger.info("="*50)
    
    # Запускаем сервер
    mcp.run()

