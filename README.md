# latest-chrome-ua

[![github-action](https://github.com/worm-holes/latest-chrome-ua-pypi/actions/workflows/publish.yml/badge.svg?branch=main)](https://github.com/worm-holes/latest-chrome-ua-pypi/actions/workflows/publish.yml)
[![license](https://img.shields.io/github/license/worm-holes/latest-chrome-ua-pypi.svg)](https://github.com/worm-holes/latest-chrome-ua-pypi/blob/main/LICENSE)
[![pypi](https://img.shields.io/pypi/v/latest-chrome-ua.svg)](https://pypi.org/project/latest-chrome-ua)

Get the latest Chrome version and a fresh Chrome User-Agent string, powered by
the [worm-holes/syncers](https://modelscope.cn/models/worm-holes/syncers)
version feed on ModelScope.

## Installation

```bash
pip install latest-chrome-ua
```

## Usage

```python
from latest_chrome_ua import latest_chrome_ua, latest_chrome_ver

# Latest Chrome version, collapsed to major: "139.0.0.0"
print(latest_chrome_ver())

# Full raw version, e.g. "139.0.6998.166"
print(latest_chrome_ver(stable=False))

# A fresh Chrome User-Agent string (Windows):
print(latest_chrome_ua())
# Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
# (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36
```

Results are cached in memory for 1 hour; pass `refresh=True` to bypass the
cache and fetch the latest value immediately. Use `timeout` to control the
HTTP request timeout (default 10 seconds).

Command line:

```bash
python -m latest_chrome_ua
```

## API

### `latest_chrome_ver(stable=True, refresh=False, timeout=10.0) -> str`

Fetches the latest Chrome version from the ModelScope feed.

- `stable`: if `True` (default), collapse to `"<major>.0.0.0"`; otherwise
  return the full version string.
- `refresh`: bypass the 1-hour in-memory cache.
- `timeout`: HTTP request timeout in seconds.

### `latest_chrome_ua(stable=True, refresh=False, timeout=10.0) -> str`

Returns a complete Chrome User-Agent string (Windows) for the latest version.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

[Apache-2.0](LICENSE)
