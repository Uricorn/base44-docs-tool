# Installation & Setup

## Quick Start

```bash
# Clone the repository
git clone https://github.com/uricorn/base44-docs-tool.git
cd base44-docs-tool

# Set up virtual environment and install dependencies
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# Scrape documentation
python3 base44_docs_scraper.py scrape --no-embeddings

# Start using
./b44 search "Google login"
```

## What You Get

- 105+ Base44 documentation pages (107,000+ words)
- Instant search and query capabilities
- Command-line interface
- HTTP API server

## System Requirements

- Python 3.10+
- macOS, Linux, or Windows
- Internet connection (for scraping)
- ~50MB disk space

## Commands

```bash
# Search documentation
./b44 search "authentication"

# Get specific page
./b44 get "/Getting-Started/Quick-start-guide"

# View stats
./b44 stats

# Update documentation
./b44 scrape
```

## Support

- [Full Documentation](README.md)
- [AI Assistant Guide](AI_ASSISTANT_PROMPT.md)
- [Issue Tracker](https://github.com/uricorn/base44-docs-tool/issues)
