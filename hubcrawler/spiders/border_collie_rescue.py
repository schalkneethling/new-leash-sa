import re
import scrapy

from w3lib.html import remove_tags
from ..items import PetItem


class BorderCollieRescueSpider(scrapy.Spider):
    name = "border_collie_rescue"
    allowed_domains = ["bordercollierescue.co.za"]
    start_urls = ["https://bordercollierescue.co.za/pets/"]

    def parse(self, response):
        # follow listing links to detail pages
        for href in response.css("article a::attr(href)").getall():
            if "/Project/" in href or "/pets/" in href:
                yield response.follow(href, self.parse_detail)

        next_page = response.css("a.next::attr(href), a.next.page-numbers::attr(href)").get()
        if next_page:
            yield response.follow(next_page, self.parse)

    def parse_detail(self, response):
        def text(sel):
            return " ".join([t.strip() for t in sel.getall() if t.strip()])

        name = response.css("h1.entry-title::text, h1::text").get(default="").strip()
        description_html = response.css(".entry-content, .post-content, article").get() or ""
        description = re.sub(r"\s+", " ", remove_tags(description_html)).strip()

        tags = response.css("a[rel='category tag']::text").getall()
        photos = response.css(".entry-content img::attr(src), article img::attr(src)").getall()
        date = response.css("time::attr(datetime), time::text").get(default="").strip()

        sex = None
        if re.search(r"\bfemale\b", description, re.I) or "Female" in tags: sex = "Female"
        if re.search(r"\bmale\b", description, re.I) or "Male" in tags: sex = "Male"

        age = re.search(r"\b(\d+\s*(?:year|yr|month|mo)s?)\b", description, re.I)
        age = age.group(1) if age else None

        location = re.search(r"\b(in|near)\s+([A-Za-z ]{3,})\b", description, re.I)
        location = location.group(2).strip() if location else None

        yield PetItem(
            name=name or None,
            sex=sex,
            age=age,
            status="Available",
            location=location,
            description=description[:4000] if description else None,
            photos=list(dict.fromkeys(photos))[:6],
            tags=tags,
            source_url=response.url,
            updated_at=date or None,
        )
