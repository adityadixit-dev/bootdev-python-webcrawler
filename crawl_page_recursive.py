import time
from urllib.parse import urlparse

from crawl import extract_page_data, normalize_url
from get_html_requests import get_html
from get_tag_from_html import get_urls_from_html


def crawl_page(base_url, current_url=None, page_data=None):
    if not current_url:
        current_url = base_url
    if not is_same_domain(base_url, current_url):
        return

    normalized_curr_url = normalize_url(current_url)
    if normalized_curr_url in page_data:
        return

    print(f"Crawling URL:{normalized_curr_url} ...")
    curr_html = get_html(current_url)
    page_data[normalized_curr_url] = extract_page_data(curr_html, current_url)
    urls_from_curr_html = get_urls_from_html(curr_html, base_url)
    for url_on_page in urls_from_curr_html:
        time.sleep(0.005)
        crawl_page(base_url, url_on_page, page_data)


def is_same_domain(base_url, current_url):
    parsed_base_url = urlparse(base_url)
    parsed_curr_url = urlparse(current_url)
    return parsed_base_url.hostname == parsed_curr_url.hostname
