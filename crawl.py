from typing import TypedDict
from urllib.parse import urlparse

from get_tag_from_html import (
    get_first_paragraph_from_html,
    get_heading_from_html,
    get_images_from_html,
    get_urls_from_html,
)


class PageData(TypedDict):
    url: str
    heading: str
    first_paragraph: str
    outgoing_links: list[str]
    image_urls: list[str]


def extract_page_data(html: str, page_url: str) -> PageData:
    return {
        "url": page_url,
        "heading": get_heading_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url),
    }


def normalize_url(input_url: str) -> str:
    parsed_url = urlparse(input_url)
    if_port = f":{parsed_url.port}" if parsed_url.port else ""
    stripped_url = f"{parsed_url.hostname}{if_port}{parsed_url.path}"
    if stripped_url.endswith("/"):
        stripped_url = stripped_url[:-1]
    return stripped_url
