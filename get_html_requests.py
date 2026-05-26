import requests


def get_html(url):
    USER_AGENT = "BootCrawler/1.0"
    try:
        r = requests.get(url, headers={"User-Agent": USER_AGENT})
    except Exception as e:
        raise Exception(f"Unable to fetch request for {url}:[ERROR]: {e}")

    if r.status_code >= 400:
        raise Exception(f"HTTP Error with code {r.status_code}")

    content_type = r.headers.get("content-type", "")
    if "text/html" not in content_type:
        raise Exception(f"Got a non-HTML response: {content_type}")

    return r.text
