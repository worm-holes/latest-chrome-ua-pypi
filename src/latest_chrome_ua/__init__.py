"""Get the latest Chrome version and a fresh Chrome User-Agent string."""

from __future__ import annotations

import time

import requests

__version__ = "0.1.0"

VERSION_URL = (
    "https://modelscope.cn/models/worm-holes/syncers/resolve/master/chrome/version"
)

UA_TEMPLATE = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/{version} Safari/537.36"
)

_CACHE_TTL = 3600.0  # seconds
_cache: dict = {"ver": "", "ts": 0.0}


def latest_chrome_ver(
    stable: bool = True, refresh: bool = False, timeout: float = 10.0
) -> str:
    """Return the latest Chrome version string.

    Args:
        stable: If True, collapse the version to "<major>.0.0.0".
        refresh: If True, bypass the cache and fetch again.
        timeout: Request timeout in seconds.

    Returns:
        The version string, e.g. "139.0.0.0" (stable) or "139.0.6998.166".
    """
    now = time.monotonic()
    if not refresh and _cache["ver"] and now - _cache["ts"] < _CACHE_TTL:
        ver = _cache["ver"]
    else:
        resp = requests.get(VERSION_URL, timeout=timeout)
        resp.raise_for_status()
        ver = resp.text.strip()
        _cache.update(ver=ver, ts=now)

    if stable:
        return ver.split(".")[0] + ".0.0.0"
    return ver


def latest_chrome_ua(
    stable: bool = True, refresh: bool = False, timeout: float = 10.0
) -> str:
    """Return a full Chrome User-Agent string for the latest version."""
    version = latest_chrome_ver(stable=stable, refresh=refresh, timeout=timeout)
    return UA_TEMPLATE.format(version=version)
