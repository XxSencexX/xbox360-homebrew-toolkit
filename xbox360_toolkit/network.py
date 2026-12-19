from __future__ import annotations

import socket
import urllib.error
import urllib.request


def check(host: str = "example.com", port: int = 443, timeout: float = 5.0) -> dict[str, str | bool]:
    result: dict[str, str | bool] = {"dns": False, "tcp": False, "https": False}
    try:
        address = socket.gethostbyname(host)
        result["dns"] = True
        result["address"] = address
        with socket.create_connection((address, port), timeout=timeout):
            result["tcp"] = True
        request = urllib.request.Request(f"https://{host}/", method="HEAD", headers={"User-Agent": "xbox360-homebrew-toolkit"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            result["https"] = 200 <= response.status < 500
    except (OSError, urllib.error.URLError) as exc:
        result["error"] = str(exc)
    return result

