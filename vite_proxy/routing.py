from django.urls import path, re_path

from . import consumers, views

websocket_urlpatterns = [
    re_path(r"^/?__vite_ping/?$", consumers.ViteWebSocketProxy.as_asgi()),
    re_path(r"^/?@vite/.*$", consumers.ViteWebSocketProxy.as_asgi()),
    re_path(r"^/?static/hmr/?$", consumers.ViteWebSocketProxy.as_asgi()),  # Vite HMR WebSocket
    re_path(r"^/?static/?$", consumers.ViteWebSocketProxy.as_asgi()),  # Vite HMR with base /static/
    re_path(r"^/?hmr/?$", consumers.ViteWebSocketProxy.as_asgi()),  # Vite HMR explicit path
    re_path(r"^/?$", consumers.ViteWebSocketProxy.as_asgi()),  # Vite HMR root connection
]

# HTTP patterns for Vite proxy
urlpatterns = [
    path("static/<path:path>", views.vite_proxy),
]
