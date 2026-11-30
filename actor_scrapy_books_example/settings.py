BOT_NAME = 'books_scraper'
LOG_LEVEL = 'INFO'

# Set depth limit to 50 since there are 50 pages of books on the books.toscrape.com
DEPTH_LIMIT = 50

SPIDER_MODULES = ['actor_scrapy_books_example.spiders']
NEWSPIDER_MODULE = 'actor_scrapy_books_example.spiders'

# Obey robots.txt rules
ROBOTSTXT_OBEY = True

TELNETCONSOLE_ENABLED = False
FEED_EXPORT_ENCODING = 'utf-8'

# Don't change the Twisted reactor unless you know what you're doing.
TWISTED_REACTOR = 'twisted.internet.asyncioreactor.AsyncioSelectorReactor'

ITEM_PIPELINES = {
    'actor_scrapy_books_example.pipelines.CleaningPipeline': 100,
}
