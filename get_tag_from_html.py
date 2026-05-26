from urllib.parse import urljoin

from bs4 import BeautifulSoup, Tag


def get_images_from_html(html, base_url):
    list_of_images = []
    s = BeautifulSoup(html, "html.parser")
    img_tags = s.find_all("img")
    for img in img_tags:
        if not isinstance(img, Tag) or "src" not in img.attrs:
            continue
        img_src = img["src"]
        if img_src.startswith("/"):
            list_of_images.append(urljoin(base_url, img_src))
        else:
            list_of_images.append(img_src)

    return list_of_images


def get_urls_from_html(html, base_url):
    list_of_urls = []
    s = BeautifulSoup(html, "html.parser")
    a_tags = s.find_all("a")
    for t in a_tags:
        if not isinstance(t, Tag) or "href" not in t.attrs:
            continue
        tag_link = t["href"]
        if tag_link.startswith("/"):
            list_of_urls.append(f"{urljoin(base_url,tag_link)}")
        else:
            list_of_urls.append(tag_link)

    return list_of_urls


def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    h_tag = soup.find("h1") or soup.find("h2")
    return h_tag.get_text(strip=True) if isinstance(h_tag, Tag) else ""


def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    main_section = soup.find("main")
    if isinstance(main_section, Tag):
        first_p = main_section.find("p")
    else:
        first_p = soup.find("p")

    return first_p.get_text(strip=True) if isinstance(first_p, Tag) else ""
