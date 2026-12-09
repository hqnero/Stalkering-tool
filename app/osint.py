import json
import socket
import urllib.parse
import urllib.request
from typing import Any


HEADERS = {"User-Agent": "StalkerTool/1.0"}


def fetch_json(url: str, timeout: float = 10.0) -> dict[str, Any]:
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        if response.status != 200:
            raise RuntimeError(f"HTTP status {response.status}")
        return json.loads(response.read().decode("utf-8"))


def is_ip(value: str) -> bool:
    try:
        socket.inet_pton(socket.AF_INET, value)
        return True
    except OSError:
        try:
            socket.inet_pton(socket.AF_INET6, value)
            return True
        except OSError:
            return False


def ip_lookup(ip_address: str) -> dict[str, Any]:
    if not is_ip(ip_address):
        raise ValueError("Please enter a valid IPv4 or IPv6 address.")
    url = f"http://ip-api.com/json/{urllib.parse.quote(ip_address)}"
    data = fetch_json(url)
    if data.get("status") != "success":
        raise RuntimeError(data.get("message", "IP lookup failed."))
    return data


def domain_lookup(domain: str) -> dict[str, Any]:
    domain = domain.strip().lower().rstrip(".")
    if not domain or any(char.isspace() for char in domain):
        raise ValueError("Please enter a valid domain name.")
    if "://" in domain or "/" in domain:
        raise ValueError("Enter only the domain name, not a URL.")

    addresses = sorted({item[4][0] for item in socket.getaddrinfo(domain, None)})
    rdap_url = f"https://rdap.org/domain/{urllib.parse.quote(domain)}"
    rdap: dict[str, Any] = {}
    try:
        rdap = fetch_json(rdap_url)
    except Exception:
        rdap = {}

    return {
        "domain": domain,
        "addresses": addresses,
        "events": rdap.get("events", []) if rdap else [],
        "entities": rdap.get("entities", []) if rdap else [],
    }


def search_links(query: str) -> list[tuple[str, str]]:
    encoded = urllib.parse.quote_plus(query)
    return [
        ("Google", f"https://www.google.com/search?q={encoded}"),
        ("GitHub", f"https://github.com/search?q={encoded}&type=users"),
        ("GitHub Code", f"https://github.com/search?q={encoded}&type=code"),
        ("YouTube", f"https://www.youtube.com/results?search_query={encoded}"),
        ("Reddit", f"https://www.reddit.com/search/?q={encoded}"),
    ]
