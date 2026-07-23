#!/usr/bin/env python3
"""
BoardBook document crawler for deIDmachine.

This script crawls a BoardBook organization page and collects all child documents
(meeting agendas, minutes, presentations, and attachments).
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from pathlib import Path
import json
from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class BoardBookCrawler:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.documents = []
        self.visited_urls = set()

    def fetch_page(self, url):
        """Fetch a page and return BeautifulSoup object."""
        try:
            logger.info(f"Fetching: {url}")
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'html.parser')
        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None

    def extract_documents(self, soup, page_url):
        """Extract document links from a page."""
        if not soup:
            return

        # Look for document links - BoardBook typically has specific classes/patterns
        # Try multiple patterns to find documents

        # Pattern 1: Look for links to PDF, Word, or other document files
        doc_extensions = ['.pdf', '.docx', '.doc', '.xlsx', '.xls', '.pptx', '.ppt']

        # Find all links
        links = soup.find_all('a', href=True)

        for link in links:
            href = link.get('href', '')
            text = link.get_text(strip=True)

            # Absolute URL
            full_url = urljoin(page_url, href)

            # Check if it's a document
            if any(full_url.lower().endswith(ext) for ext in doc_extensions):
                doc_info = {
                    'title': text or urlparse(full_url).path.split('/')[-1],
                    'url': full_url,
                    'type': self._get_file_type(full_url),
                    'discovered_on': page_url,
                    'timestamp': datetime.now().isoformat()
                }

                if full_url not in self.visited_urls:
                    self.documents.append(doc_info)
                    logger.info(f"Found document: {doc_info['title']}")
                    self.visited_urls.add(full_url)

        # Pattern 2: Look for common BoardBook meeting/agenda containers
        # BoardBook often has specific class structures for documents

        # Look for table cells or divs that contain document references
        for elem in soup.find_all(['tr', 'div', 'li']):
            elem_text = elem.get_text()
            for ext in doc_extensions:
                if ext in elem_text.lower():
                    # Try to find href in this element
                    doc_links = elem.find_all('a', href=True)
                    for doc_link in doc_links:
                        href = doc_link.get('href', '')
                        if ext in href.lower():
                            full_url = urljoin(page_url, href)
                            if full_url not in self.visited_urls:
                                title = doc_link.get_text(strip=True) or urlparse(full_url).path.split('/')[-1]
                                doc_info = {
                                    'title': title,
                                    'url': full_url,
                                    'type': self._get_file_type(full_url),
                                    'discovered_on': page_url,
                                    'timestamp': datetime.now().isoformat()
                                }
                                self.documents.append(doc_info)
                                logger.info(f"Found document: {doc_info['title']}")
                                self.visited_urls.add(full_url)

    def _get_file_type(self, url):
        """Determine file type from URL."""
        url_lower = url.lower()
        if url_lower.endswith('.pdf'):
            return 'PDF'
        elif url_lower.endswith(('.docx', '.doc')):
            return 'Word'
        elif url_lower.endswith(('.xlsx', '.xls')):
            return 'Spreadsheet'
        elif url_lower.endswith(('.pptx', '.ppt')):
            return 'Presentation'
        else:
            return 'Document'

    def crawl(self, max_depth=2):
        """Crawl the BoardBook organization page."""
        logger.info(f"Starting crawl of {self.base_url}")

        soup = self.fetch_page(self.base_url)
        self.extract_documents(soup, self.base_url)

        # Extract links to meeting/board pages for deeper crawling
        if soup and max_depth > 1:
            links = soup.find_all('a', href=True)
            meeting_links = []

            for link in links:
                href = link.get('href', '')
                full_url = urljoin(self.base_url, href)

                # Look for meeting/board related URLs
                if any(keyword in full_url.lower() for keyword in ['meeting', 'board', 'agenda', 'minutes', 'public']):
                    if full_url not in self.visited_urls and self.base_url in full_url:
                        meeting_links.append(full_url)

            # Crawl meeting pages
            for meeting_url in meeting_links[:10]:  # Limit to avoid too many requests
                if meeting_url not in self.visited_urls:
                    self.visited_urls.add(meeting_url)
                    soup = self.fetch_page(meeting_url)
                    self.extract_documents(soup, meeting_url)

    def download_documents(self, output_dir=None):
        """Download collected documents."""
        if output_dir is None:
            output_dir = Path('boardbook_documents')

        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"Downloading {len(self.documents)} documents to {output_dir}")

        for i, doc in enumerate(self.documents, 1):
            try:
                logger.info(f"Downloading ({i}/{len(self.documents)}): {doc['title']}")
                response = self.session.get(doc['url'], timeout=30)
                response.raise_for_status()

                # Sanitize filename
                filename = self._sanitize_filename(doc['title'])
                if not filename:
                    filename = f"document_{i}"

                # Add extension if missing
                if not any(filename.lower().endswith(ext) for ext in ['.pdf', '.docx', '.xlsx', '.pptx']):
                    ext = self._get_extension_from_url(doc['url'])
                    filename = f"{filename}{ext}"

                file_path = output_dir / filename
                with open(file_path, 'wb') as f:
                    f.write(response.content)

                logger.info(f"Saved: {file_path}")
                doc['local_path'] = str(file_path)
            except Exception as e:
                logger.error(f"Failed to download {doc['title']}: {e}")

    def _sanitize_filename(self, filename):
        """Sanitize filename for filesystem."""
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        return filename.strip()

    def _get_extension_from_url(self, url):
        """Extract file extension from URL."""
        path = urlparse(url).path
        if '.' in path:
            return '.' + path.split('.')[-1]
        return '.bin'

    def save_manifest(self, output_file='boardbook_manifest.json'):
        """Save document manifest to JSON file."""
        manifest = {
            'source_url': self.base_url,
            'crawled_at': datetime.now().isoformat(),
            'total_documents': len(self.documents),
            'documents': self.documents
        }

        with open(output_file, 'w') as f:
            json.dump(manifest, f, indent=2)

        logger.info(f"Manifest saved to {output_file}")

    def print_summary(self):
        """Print summary of discovered documents."""
        logger.info("\n" + "="*60)
        logger.info("BOARDBOOK CRAWL SUMMARY")
        logger.info("="*60)
        logger.info(f"Total documents found: {len(self.documents)}")

        by_type = {}
        for doc in self.documents:
            doc_type = doc['type']
            by_type[doc_type] = by_type.get(doc_type, 0) + 1

        logger.info("\nDocuments by type:")
        for doc_type, count in sorted(by_type.items()):
            logger.info(f"  {doc_type}: {count}")

        logger.info("\nDocuments:")
        for doc in self.documents:
            logger.info(f"  - {doc['title']}")
            logger.info(f"    Type: {doc['type']}")
            logger.info(f"    URL: {doc['url']}")


def main():
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description='Crawl BoardBook and collect documents',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Crawl and generate manifest
  python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643"

  # Crawl and download all documents
  python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643" --download

  # Crawl with custom output directory
  python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643" \\
    --download --output-dir ./my_documents

  # Crawl deeper (more pages)
  python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643" --depth 3
        """
    )
    parser.add_argument('url', help='BoardBook organization URL')
    parser.add_argument('--download', action='store_true', help='Download documents')
    parser.add_argument('--output-dir', default='boardbook_documents', help='Output directory for downloads')
    parser.add_argument('--manifest', default='boardbook_manifest.json', help='Manifest file path')
    parser.add_argument('--depth', type=int, default=2, help='Crawl depth (default: 2)')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')

    args = parser.parse_args()

    if not args.url:
        parser.print_help()
        sys.exit(1)

    crawler = BoardBookCrawler(args.url)
    crawler.crawl(max_depth=args.depth)

    crawler.print_summary()
    crawler.save_manifest(args.manifest)

    if args.download:
        logger.info(f"\nStarting document downloads...")
        crawler.download_documents(args.output_dir)
        logger.info(f"Download complete. Documents saved to: {args.output_dir}")


if __name__ == '__main__':
    main()
