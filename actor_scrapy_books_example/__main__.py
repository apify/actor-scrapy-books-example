from __future__ import annotations

import os

from apify.scrapy import initialize_logging, run_scrapy_actor

# Import your main Actor coroutine here.
from .main import main

# Point Scrapy at the settings module.
os.environ['SCRAPY_SETTINGS_MODULE'] = 'actor_scrapy_books_example.settings'


if __name__ == '__main__':
    initialize_logging()
    run_scrapy_actor(main())
