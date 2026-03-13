import asyncio
from sources import SOURCES
from crawler.crawler import crawl_page
from extraction.llm_extractor import extract_country_data
from storage.csv_writer import save_to_csv

results = []

async def run():

    for country, urls in SOURCES.items():

        for url in urls:

            print(f"Crawling {url}")

            content = await crawl_page(url)

            # Skip if crawling failed
            if not content:
                print(f"Skipping {url} (crawl failed)")
                continue

            # Extract structured data using LLM
            data = extract_country_data(content)

            if data:
                results.append(data)

    # Save results after crawling finishes
    if results:
        save_to_csv(results)
        print("Data saved to data/countries.csv")


if __name__ == "__main__":
    asyncio.run(run())