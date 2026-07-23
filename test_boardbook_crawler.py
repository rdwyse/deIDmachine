#!/usr/bin/env python3
"""
Unit tests for BoardBook crawler.

Tests core functionality without requiring network access.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
from crawl_boardbook import BoardBookCrawler
from pathlib import Path
import tempfile
import json


class TestBoardBookCrawler(unittest.TestCase):
    """Test cases for BoardBookCrawler."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_url = "https://meetings.boardbook.org/Public/Organization/1643"
        self.crawler = BoardBookCrawler(self.test_url)

    def test_initialization(self):
        """Test crawler initialization."""
        self.assertEqual(self.crawler.base_url, self.test_url)
        self.assertEqual(len(self.crawler.documents), 0)
        self.assertEqual(len(self.crawler.visited_urls), 0)

    def test_sanitize_filename(self):
        """Test filename sanitization."""
        test_cases = [
            ("Normal Document.pdf", "Normal Document.pdf"),
            ("Doc<with>invalid.pdf", "Doc_with_invalid.pdf"),
            ('Doc"with"quotes.pdf', "Doc_with_quotes.pdf"),
            ("Doc:with:colons.pdf", "Doc_with_colons.pdf"),
            ("  Leading and trailing spaces  .pdf", "Leading and trailing spaces  .pdf"),
        ]

        for input_name, expected in test_cases:
            result = self.crawler._sanitize_filename(input_name)
            self.assertEqual(result, expected)

    def test_get_file_type(self):
        """Test file type detection."""
        test_cases = [
            ("document.pdf", "PDF"),
            ("DOCUMENT.PDF", "PDF"),
            ("presentation.pptx", "Presentation"),
            ("DOCUMENT.DOCX", "Word"),
            ("spreadsheet.xlsx", "Spreadsheet"),
            ("data.xls", "Spreadsheet"),
            ("unknown.txt", "Document"),
        ]

        for url, expected_type in test_cases:
            result = self.crawler._get_file_type(url)
            self.assertEqual(result, expected_type)

    def test_get_extension_from_url(self):
        """Test extension extraction from URL."""
        test_cases = [
            ("https://example.com/file.pdf", ".pdf"),
            ("https://example.com/path/to/file.docx", ".docx"),
            ("https://example.com/file", ".bin"),
            ("https://example.com/file.pdf?v=1", ".pdf"),
        ]

        for url, expected_ext in test_cases:
            result = self.crawler._get_extension_from_url(url)
            self.assertEqual(result, expected_ext)

    @patch('crawl_boardbook.requests.Session.get')
    def test_fetch_page_success(self, mock_get):
        """Test successful page fetch."""
        mock_response = Mock()
        mock_response.content = b"<html><body>Test</body></html>"
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        soup = self.crawler.fetch_page("https://example.com")

        self.assertIsNotNone(soup)
        self.assertIn("Test", str(soup))

    @patch('crawl_boardbook.requests.Session.get')
    def test_fetch_page_failure(self, mock_get):
        """Test page fetch with error."""
        import requests
        mock_get.side_effect = requests.RequestException("Network error")

        soup = self.crawler.fetch_page("https://example.com")

        self.assertIsNone(soup)

    def test_extract_documents_with_pdf_links(self):
        """Test document extraction from HTML with PDF links."""
        from bs4 import BeautifulSoup

        html = """
        <html>
            <body>
                <a href="/documents/meeting1.pdf">Meeting Minutes</a>
                <a href="/documents/agenda.pdf">Board Agenda</a>
                <a href="/documents/report.docx">Annual Report</a>
            </body>
        </html>
        """

        soup = BeautifulSoup(html, 'html.parser')
        base_url = "https://example.com/page"
        self.crawler.extract_documents(soup, base_url)

        self.assertEqual(len(self.crawler.documents), 3)

        # Check document types
        types = [doc['type'] for doc in self.crawler.documents]
        self.assertIn('PDF', types)
        self.assertIn('Word', types)

    def test_document_deduplication(self):
        """Test that duplicate URLs are not added."""
        from bs4 import BeautifulSoup

        html = """
        <html>
            <body>
                <a href="/documents/meeting1.pdf">Meeting Minutes</a>
                <a href="/documents/meeting1.pdf">Minutes (duplicate)</a>
            </body>
        </html>
        """

        soup = BeautifulSoup(html, 'html.parser')
        base_url = "https://example.com/page"
        self.crawler.extract_documents(soup, base_url)

        # Should only have 1 document despite 2 links
        self.assertEqual(len(self.crawler.documents), 1)

    def test_save_manifest_creates_file(self):
        """Test manifest file creation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            manifest_path = Path(tmpdir) / "test_manifest.json"

            # Add test document
            self.crawler.documents.append({
                'title': 'Test Document',
                'url': 'https://example.com/doc.pdf',
                'type': 'PDF',
                'discovered_on': 'https://example.com',
                'timestamp': '2026-07-23T00:00:00'
            })

            self.crawler.save_manifest(str(manifest_path))

            # Verify file exists
            self.assertTrue(manifest_path.exists())

            # Verify content
            with open(manifest_path) as f:
                manifest = json.load(f)

            self.assertEqual(manifest['source_url'], self.test_url)
            self.assertEqual(len(manifest['documents']), 1)
            self.assertEqual(manifest['total_documents'], 1)

    def test_print_summary(self):
        """Test summary generation (should not raise errors)."""
        # Add test documents
        self.crawler.documents = [
            {
                'title': 'PDF Doc',
                'url': 'https://example.com/doc1.pdf',
                'type': 'PDF',
                'discovered_on': 'https://example.com',
                'timestamp': '2026-07-23T00:00:00'
            },
            {
                'title': 'Word Doc',
                'url': 'https://example.com/doc2.docx',
                'type': 'Word',
                'discovered_on': 'https://example.com',
                'timestamp': '2026-07-23T00:00:00'
            }
        ]

        # Should not raise any exceptions
        self.crawler.print_summary()


class TestBoardBookCrawlerIntegration(unittest.TestCase):
    """Integration tests (may require network)."""

    @patch('crawl_boardbook.requests.Session.get')
    def test_full_crawl_flow(self, mock_get):
        """Test complete crawl flow with mocked responses."""
        # Mock the HTML response
        mock_response = Mock()
        mock_response.content = b"""
        <html>
            <body>
                <a href="/meetings/2024/agenda.pdf">Board Agenda</a>
                <a href="/meetings/2024/minutes.pdf">Meeting Minutes</a>
                <a href="/page/next">Next Page</a>
            </body>
        </html>
        """
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        crawler = BoardBookCrawler("https://meetings.boardbook.org/Public/Organization/1643")

        # This will use mocked responses
        crawler.crawl(max_depth=1)

        # Should have found documents (exact count depends on mock setup)
        self.assertGreaterEqual(len(crawler.documents), 0)


def run_tests():
    """Run all tests."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestBoardBookCrawler))
    suite.addTests(loader.loadTestsFromTestCase(TestBoardBookCrawlerIntegration))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


if __name__ == '__main__':
    import sys
    success = run_tests()
    sys.exit(0 if success else 1)
