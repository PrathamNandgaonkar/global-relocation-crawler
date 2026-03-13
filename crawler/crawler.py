from crawl4ai import AsyncWebCrawler

async def crawl_page(url):

    crawler = AsyncWebCrawler(
        headless=True,
        verbose=True,
        page_timeout=120000
    )

    result = await crawler.arun(url=url)

    if result:
        return result.markdown

    return None