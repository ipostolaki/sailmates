import httpx
from django.http import HttpResponse

VITE_DEV_SERVER = "http://vite:5173"

# Hop-by-hop headers that should not be forwarded
HOP_BY_HOP_HEADERS = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "content-length",
}


async def vite_proxy(request, path=""):
    """Proxy HTTP requests to Vite dev server"""
    # Vite is configured with base: '/static/', so we need to include /static/ in the path
    target_url = f"{VITE_DEV_SERVER}/static/{path}"

    # Filter out headers that shouldn't be forwarded
    request_headers = {k: v for k, v in request.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS}

    # Override Host header to match Vite's allowedHosts
    request_headers["Host"] = "vite:5173"

    async with httpx.AsyncClient() as client:
        response = await client.request(
            method=request.method,
            url=target_url,
            headers=request_headers,
            content=request.body if request.method in ("POST", "PUT", "PATCH") else None,
        )

    # Filter out hop-by-hop response headers
    response_headers = {k: v for k, v in response.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS}

    return HttpResponse(
        response.content,
        status=response.status_code,
        headers=response_headers,
    )
