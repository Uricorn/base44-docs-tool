# Contributing to Base44 Documentation Tool

## Quick Start for Contributors

```bash
# Fork the repository and clone your fork
git clone https://github.com/YOUR_USERNAME/base44-docs-tool.git
cd base44-docs-tool

# Set up development environment
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# Test your setup
python3 base44_docs_scraper.py stats
```

## Development Guidelines

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings for public functions

### Testing Changes
Before submitting a PR:
```bash
# Test basic functionality
python3 base44_docs_scraper.py index    # Should show 100+ pages
python3 base44_docs_scraper.py search "authentication"
python3 base44_docs_scraper.py stats
```

### Areas for Contribution

#### Bug Fixes
- Scraping issues with new Base44 docs structure
- Search result relevance improvements

#### Features
- Additional output formats
- Enhanced search capabilities
- Performance optimizations

#### Documentation
- Usage examples and tutorials
- Integration guides

## Submitting Changes

### Pull Request Process
1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Make** your changes with clear commit messages
4. **Test** thoroughly
5. **Submit** a pull request

### Commit Message Format
```
type: brief description

- Details if needed
- Reference issues: Fixes #123
```

Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`

## Architecture Overview

### Core Components
- `base44_docs_scraper.py` - Main scraper and CLI
- `cursor_integration.py` - API for integrations
- `quick_search.py` - Streamlined search interface
- `b44` - Convenience shell script

### How It Works
1. Fetches page list from `https://docs.base44.com/llms.txt`
2. Scrapes each page with Playwright
3. Stores content in SQLite database
4. Provides search via CLI and API

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow

Thank you for contributing!
