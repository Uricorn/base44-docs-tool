#!/usr/bin/env python3
"""
AI Helper Script for Base44 Documentation Tool
Provides AI-optimized functions for better integration
"""

import json
import sys
from base44_docs_scraper import Base44DocsScraper

class AIHelper:
    def __init__(self):
        self.scraper = Base44DocsScraper()
    
    def smart_search(self, query, max_results=3):
        """AI-optimized search that returns structured results."""
        results = self.scraper.search(query, limit=max_results)
        
        if not results:
            # Try broader search by splitting query
            words = query.split()
            if len(words) > 1:
                for word in words:
                    results = self.scraper.search(word, limit=max_results)
                    if results:
                        break
        
        formatted_results = []
        for result in results:
            formatted_results.append({
                'title': result['title'],
                'section': result['section'],
                'url': result['url'],
                'content_preview': self._clean_content(result.get('content', '')[:300]),
                'word_count': result['word_count']
            })
        
        return {
            'query': query,
            'total_results': len(formatted_results),
            'results': formatted_results
        }
    
    def get_quick_answer(self, query):
        """Get a quick, formatted answer."""
        results = self.smart_search(query, max_results=1)
        
        if not results['results']:
            return {
                'answer': f"No documentation found for '{query}'.",
                'source': None,
                'suggestions': [
                    "Try broader search terms",
                    "Check different sections"
                ]
            }
        
        best_result = results['results'][0]
        return {
            'answer': f"Found in Base44 docs: {best_result['title']}",
            'source': {
                'title': best_result['title'],
                'url': best_result['url'],
                'section': best_result['section']
            }
        }
    
    def _clean_content(self, content):
        """Clean content for display."""
        return content.replace('\n', ' ').replace('  ', ' ').strip()[:200]

def main():
    """CLI interface for AI helper."""
    if len(sys.argv) < 2:
        print("Usage: python3 ai_helper.py <command> [query]")
        print("Commands:")
        print("  smart-search <query>    - AI-optimized search")
        print("  quick-answer <query>    - Get quick formatted answer")
        sys.exit(1)
    
    helper = AIHelper()
    command = sys.argv[1]
    
    if command == "smart-search" and len(sys.argv) > 2:
        query = " ".join(sys.argv[2:])
        result = helper.smart_search(query)
        print(json.dumps(result, indent=2))
    
    elif command == "quick-answer" and len(sys.argv) > 2:
        query = " ".join(sys.argv[2:])
        result = helper.get_quick_answer(query)
        print(json.dumps(result, indent=2))
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
