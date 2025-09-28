# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class PetItem(scrapy.Item):
    name = scrapy.Field()
    sex = scrapy.Field()
    age = scrapy.Field()
    status = scrapy.Field()
    location = scrapy.Field()
    description = scrapy.Field()
    photos = scrapy.Field()
    tags = scrapy.Field()
    source_url = scrapy.Field()
    updated_at = scrapy.Field()
