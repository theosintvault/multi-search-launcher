# Multi-Search Launcher

Sends a query to configured search engines and records each request result. Requests run concurrently. The tool reports the HTTP status and result URL; it does not collect or parse the search results page.

## Search engines

The current configuration includes Google, Bing, DuckDuckGo, Yandex, GitHub, Shodan, Censys, Have I Been Pwned, Wayback Machine, Twitter, and Reddit.

## Requirements

Python 3.10 or later. Install the dependencies:

```sh
python -m pip install -r requirements.txt
```

## Run a search

```sh
python multi_search_launcher.py search "example query"
```

Run searches from a text file, one query per line:

```sh
python multi_search_launcher.py batch queries.txt
```

List configured categories and engines:

```sh
python multi_search_launcher.py list-categories
python multi_search_launcher.py list-engines general
```

The command-line tool prints JSON results. Search engines can block requests, return errors, or change their URLs. Check the response status before treating a request as successful.
