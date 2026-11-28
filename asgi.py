import os
from typing import Any

from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application

# Set Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")

# Initialize Django ASGI application
django_asgi_app = get_asgi_application()

# Import after Django setup
from vite_proxy.routing import websocket_urlpatterns  # noqa: E402 - must import after get_asgi_application()

# Create HTTP routing for Vite static files
http_routes: list[Any] = [
    # Proxy all /static/ requests to Vite in dev mode
]

# Combine everything
application = ProtocolTypeRouter(
    {
        "http": django_asgi_app,  # Django handles all HTTP
        "websocket": URLRouter(websocket_urlpatterns),  # Vite proxy handles WebSockets
    }
)
