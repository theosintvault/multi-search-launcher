# Multi-Search Launcher

A Python utility that submits a query to configured public search engines concurrently and records the returned request status and URL.

## Run

```sh
python multi_search_launcher.py search "example query"
python multi_search_launcher.py list-categories
python multi_search_launcher.py stats
```

The tool records request metadata and HTTP status. It does not parse or reproduce search result pages.

## Dependency

```sh
python -m pip install aiohttp
```

## Tests

```sh
python -m pip install pytest
pytest
```
