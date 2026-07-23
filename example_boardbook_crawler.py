#!/usr/bin/env python3
"""
Example: Using the BoardBook crawler with deIDmachine.

This example demonstrates how to:
1. Crawl a BoardBook organization page
2. Generate a document manifest
3. Integrate discovered documents with deIDmachine
"""

from crawl_boardbook import BoardBookCrawler
from pathlib import Path
import json


def example_basic_crawl():
    """Example 1: Basic crawl and manifest generation."""
    print("=" * 60)
    print("Example 1: Basic Crawl and Manifest Generation")
    print("=" * 60)

    url = "https://meetings.boardbook.org/Public/Organization/1643"
    crawler = BoardBookCrawler(url)

    # Perform the crawl
    crawler.crawl(max_depth=2)

    # Print summary
    crawler.print_summary()

    # Save manifest
    crawler.save_manifest('example_manifest.json')

    return crawler


def example_download_documents():
    """Example 2: Crawl and download documents."""
    print("\n" + "=" * 60)
    print("Example 2: Crawl and Download Documents")
    print("=" * 60)

    url = "https://meetings.boardbook.org/Public/Organization/1643"
    crawler = BoardBookCrawler(url)

    # Perform the crawl
    crawler.crawl(max_depth=2)

    # Download all discovered documents
    crawler.download_documents('example_boardbook_docs')

    # Save manifest
    crawler.save_manifest('example_manifest_with_downloads.json')

    return crawler


def example_programmatic_usage():
    """Example 3: Use crawler programmatically in Python code."""
    print("\n" + "=" * 60)
    print("Example 3: Programmatic Usage")
    print("=" * 60)

    url = "https://meetings.boardbook.org/Public/Organization/1643"
    crawler = BoardBookCrawler(url)

    # Crawl with custom depth
    crawler.crawl(max_depth=3)

    # Access documents directly
    print(f"\nFound {len(crawler.documents)} documents:")
    for doc in crawler.documents:
        print(f"  - {doc['title']}")
        print(f"    URL: {doc['url']}")
        print(f"    Type: {doc['type']}")

    # Filter documents by type
    pdfs = [d for d in crawler.documents if d['type'] == 'PDF']
    print(f"\nFound {len(pdfs)} PDF documents")

    # Generate custom manifest
    custom_manifest = {
        'source_url': url,
        'document_count': len(crawler.documents),
        'pdf_count': len(pdfs),
        'documents': crawler.documents
    }

    with open('example_custom_manifest.json', 'w') as f:
        json.dump(custom_manifest, f, indent=2)

    return crawler


def example_integration_with_deidmachine():
    """Example 4: Integration with deIDmachine artifact creation."""
    print("\n" + "=" * 60)
    print("Example 4: Integration with deIDmachine")
    print("=" * 60)

    url = "https://meetings.boardbook.org/Public/Organization/1643"
    crawler = BoardBookCrawler(url)

    # Crawl
    crawler.crawl(max_depth=2)

    # Save manifest for deIDmachine ingestion
    crawler.save_manifest('boardbook_source_manifest.json')

    # Create a deIDmachine-ready document list
    deid_input = {
        'source': {
            'type': 'boardbook_organization',
            'url': url,
            'crawled_at': crawler.documents[0]['timestamp'] if crawler.documents else None
        },
        'documents': [
            {
                'source_url': doc['url'],
                'title': doc['title'],
                'document_type': doc['type'],
                'discovered_on': doc['discovered_on'],
                'status': 'pending_ingestion'
            }
            for doc in crawler.documents
        ]
    }

    with open('boardbook_deidmachine_input.json', 'w') as f:
        json.dump(deid_input, f, indent=2)

    print(f"\nGenerated deIDmachine input with {len(deid_input['documents'])} documents")
    print("Ready for ingestion into deIDmachine artifact pipeline")

    return crawler


def main():
    """Run all examples."""
    import sys

    if len(sys.argv) > 1:
        example_num = sys.argv[1]
        if example_num == '1':
            example_basic_crawl()
        elif example_num == '2':
            example_download_documents()
        elif example_num == '3':
            example_programmatic_usage()
        elif example_num == '4':
            example_integration_with_deidmachine()
        else:
            print("Usage: python example_boardbook_crawler.py [1|2|3|4]")
            print("  1 - Basic crawl and manifest")
            print("  2 - Crawl and download documents")
            print("  3 - Programmatic usage")
            print("  4 - Integration with deIDmachine")
    else:
        print("BoardBook Crawler Examples")
        print("=" * 60)
        print("\nUsage: python example_boardbook_crawler.py [example_number]")
        print("\nAvailable examples:")
        print("  1 - Basic crawl and manifest generation")
        print("  2 - Crawl and download documents")
        print("  3 - Programmatic usage (filter, custom manifests)")
        print("  4 - Integration with deIDmachine artifact pipeline")
        print("\nExample:")
        print("  python example_boardbook_crawler.py 1")


if __name__ == '__main__':
    main()
