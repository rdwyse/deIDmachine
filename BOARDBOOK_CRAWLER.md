# BoardBook Document Crawler

A tool for crawling BoardBook meeting organization pages and collecting child documents (agendas, minutes, presentations, attachments).

## Overview

This crawler is designed to systematically extract documents from BoardBook public meetings pages. It supports:

- **Document Discovery**: Finds all document links on a BoardBook organization page
- **Recursive Crawling**: Follows links to meeting pages and board pages
- **Multiple File Types**: Identifies and collects PDFs, Word documents, Excel spreadsheets, and presentations
- **Document Metadata**: Preserves document titles, URLs, types, and discovery timestamps
- **Automated Downloads**: Optionally downloads all discovered documents
- **Manifest Generation**: Creates a JSON manifest of all discovered documents

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage - Discover Documents

```bash
python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643"
```

This generates:
- Console output with summary
- `boardbook_manifest.json` - JSON file listing all discovered documents

### Download Documents

```bash
python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643" --download
```

Options:
- `--download` - Download all discovered documents
- `--output-dir` - Directory to save documents (default: `boardbook_documents`)
- `--manifest` - Path for manifest file (default: `boardbook_manifest.json`)
- `--depth` - Crawl depth for following links (default: 2)

### Examples

```bash
# Crawl and generate manifest only
python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643"

# Crawl and download to custom directory
python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643" \
  --download --output-dir ./archive

# Deeper crawl (follow more pages)
python crawl_boardbook.py "https://meetings.boardbook.org/Public/Organization/1643" \
  --depth 3 --download
```

## Output

### Console Output

The crawler prints a summary showing:
- Total documents found
- Documents grouped by type (PDF, Word, Spreadsheet, Presentation)
- Document listing with titles, types, and URLs

Example:
```
============================================================
BOARDBOOK CRAWL SUMMARY
============================================================
Total documents found: 15

Documents by type:
  PDF: 12
  Word: 2
  Spreadsheet: 1

Documents:
  - 2024 Board Meeting Minutes
    Type: PDF
    URL: https://meetings.boardbook.org/...
  ...
```

### Manifest File (JSON)

Creates a structured JSON file with all discovered documents:

```json
{
  "source_url": "https://meetings.boardbook.org/Public/Organization/1643",
  "crawled_at": "2026-07-23T22:40:00.000000",
  "total_documents": 15,
  "documents": [
    {
      "title": "2024 Board Meeting Minutes",
      "url": "https://meetings.boardbook.org/...",
      "type": "PDF",
      "discovered_on": "https://meetings.boardbook.org/...",
      "timestamp": "2026-07-23T22:40:00.000000",
      "local_path": "boardbook_documents/2024_Board_Meeting_Minutes.pdf"
    }
  ]
}
```

### Downloaded Documents

When using `--download`, documents are saved to the specified directory with:
- Sanitized filenames
- Preserved file extensions
- Flat directory structure (no subdirectories)

## Integration with deIDmachine

The BoardBook crawler provides source documents for the deIDmachine de-identification pipeline:

1. **Discovery Phase**: Crawler discovers and inventories documents
2. **Manifest Generation**: Creates structured record of source material
3. **Document Ingestion**: Downloaded documents can be ingested into deIDmachine
4. **Artifact Creation**: Each document becomes a deIDmachine Artifact
5. **De-identification**: Documents are processed through the ESA framework

## Implementation Details

### Discovery Methods

The crawler uses multiple strategies to find documents:

1. **File Extension Scanning**: Looks for URLs ending in common document extensions
2. **Pattern Matching**: Searches for known document containers in HTML
3. **Link Analysis**: Examines links in tables, lists, and divs

### Supported File Types

- **PDF** (.pdf)
- **Word Documents** (.docx, .doc)
- **Spreadsheets** (.xlsx, .xls)
- **Presentations** (.pptx, .ppt)

### Error Handling

- Logs network errors without stopping crawl
- Continues on download failures
- Tracks visited URLs to prevent duplicates
- Validates URLs before processing

## Network Considerations

- Uses proper User-Agent header for compatibility
- Implements request timeouts
- Respects HTTP connection limits
- Supports proxy environments

## Limitations

- **Scope**: Only processes public BoardBook pages (as configured in URL)
- **Depth**: Configurable crawl depth to control request volume
- **Rate Limiting**: Single-threaded to respect server resources
- **JavaScript**: Does not execute JavaScript - only processes static HTML

## Troubleshooting

### No documents found

- Verify the URL is correct and publicly accessible
- Check if BoardBook page structure differs from expected
- Try increasing `--depth` value
- Check console output for errors

### Download failures

- Check network connectivity
- Verify permissions in output directory
- Some files may require authentication (not handled by crawler)
- Review error messages in console output

### Large crawls

- Use `--depth 1` to limit scope
- Monitor disk space if downloading
- Consider splitting large crawls into multiple runs

## Future Enhancements

Potential improvements:

- JavaScript rendering for dynamic content
- Authentication support for private meetings
- Parallel downloads for performance
- Incremental crawls (skip previously downloaded)
- Document metadata extraction (dates, authors)
- Filter by date range or document type
- Support for meeting-specific pages
