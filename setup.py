#!/usr/bin/env python3
"""
Setup script for Base44 Docs Scraper
"""

import subprocess
import sys
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f">>> {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"    Done")
        return True
    except subprocess.CalledProcessError as e:
        print(f"    Failed: {e.stderr}")
        return False

def main():
    """Main setup function."""
    print("Setting up Base44 Documentation Scraper")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 10):
        print("Error: Python 3.10 or higher is required")
        print(f"You have: Python {sys.version_info.major}.{sys.version_info.minor}")
        sys.exit(1)
    
    print(f"Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        print("\nFailed to install dependencies. Try running manually:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Install Playwright browsers
    if not run_command("playwright install chromium", "Installing Playwright browser"):
        print("\nFailed to install Playwright browser. Try running manually:")
        print("   playwright install chromium")
        sys.exit(1)
    
    # Make scripts executable
    for script in ["base44_docs_scraper.py", "b44"]:
        script_path = Path(script)
        if script_path.exists():
            script_path.chmod(0o755)
    
    print("\nSetup completed!")
    print("\nNext steps:")
    print("1. Scrape documentation: python3 base44_docs_scraper.py scrape --no-embeddings")
    print("2. Search: python3 base44_docs_scraper.py search 'your query'")
    print("3. Or use: ./b44 search 'your query'")

if __name__ == "__main__":
    main()
