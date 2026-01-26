# AI Assistant Instructions for Base44 Documentation Tool

## Quick Recognition

When you see this file (`AI_ASSISTANT_PROMPT.md`) in a project, the **Base44 Documentation Tool** is available.

## What This Tool Does

Provides instant access to Base44 documentation (105+ pages, 107K words) through:
- Quick searches for any Base44-related questions
- Specific page retrieval for detailed information
- Local SQLite database for fast queries

## How to Use It

### Essential Commands

```bash
# Search documentation
./b44 search "your query here"
./b44 search "Google login" --section Integrations

# Get specific page
./b44 get "/Getting-Started/Quick-start-guide"

# View stats
./b44 stats
```

## When to Use This Tool

**Use when user asks about:**
- Base44 features, setup, or configuration
- Integrations (SSO, payments, APIs)
- Troubleshooting Base44-related issues
- Any Base44 documentation

## Documentation Sections

| Section | Topics |
|---------|--------|
| Account & Billing | Plans, credits, workspaces |
| Building Your App | AI agents, automations, design |
| Developers | CLI, SDK, API reference |
| Enterprise | SSO, workspace domains |
| Getting Started | Quick start, prompts, templates |
| Integrations | AI, Slack, Stripe, Zapier |
| Setting Up Your App | Access, login, security, domains |

## Best Practices

1. **Search first, then get details**
   ```bash
   ./b44 search "payment gateway"
   ./b44 get "/Integrations/Stripe-integration"
   ```

2. **Use section filters for targeted results**
   ```bash
   ./b44 search "authentication" --section "Setting Up Your App"
   ```

3. **Provide direct answers** - Extract relevant info and present clearly

## Troubleshooting

- If `./b44` not found: Run `chmod +x b44`
- If no data: Run `./b44 scrape` to populate database
- If outdated: Run `./b44 scrape` to update
