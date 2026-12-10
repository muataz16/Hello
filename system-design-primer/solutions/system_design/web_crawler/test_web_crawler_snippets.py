import unittest
from collections import deque
from types import SimpleNamespace

from web_crawler_snippets import Crawler


class PagesDataStoreStub(object):

    def __init__(self, pages):
        self.pages = deque(pages)
        self.crawled_urls = []

    def extract_max_priority_page(self):
        if not self.pages:
            return None
        return self.pages.popleft()

    def crawled_similar(self, signature):
        return False

    def add_link_to_crawl(self, url):
        pass

    def remove_link_to_crawl(self, url):
        self.crawled_urls.append(url)

    def insert_crawled_link(self, url, signature):
        pass


class IndexQueueStub(object):

    def __init__(self):
        self.pages = []

    def generate(self, page):
        self.pages.append(page)


class CrawlerTests(unittest.TestCase):

    def test_crawl_processes_each_page_without_discarding_next_page(self):
        pages = [
            SimpleNamespace(url='https://example.com/1', child_urls=[], signature='1'),
            SimpleNamespace(url='https://example.com/2', child_urls=[], signature='2'),
        ]
        data_store = PagesDataStoreStub(pages)
        reverse_index_queue = IndexQueueStub()
        doc_index_queue = IndexQueueStub()
        crawler = Crawler([], data_store, reverse_index_queue, doc_index_queue)

        crawler.crawl()

        self.assertEqual(data_store.crawled_urls, [page.url for page in pages])
        self.assertEqual(reverse_index_queue.pages, pages)
        self.assertEqual(doc_index_queue.pages, pages)


if __name__ == '__main__':
    unittest.main()
