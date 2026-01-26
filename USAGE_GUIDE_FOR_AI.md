# AI Assistant Usage Guide for Base44 Documentation Tool

## Recognition

**This tool is available when you see:**
- `AI_ASSISTANT_PROMPT.md`
- `.ai-tools.json`
- `b44` (executable script)

## Quick Start Commands

```bash
# Search for anything Base44 related
./b44 search "your question here"

# Get specific documentation page
./b44 get "/Getting-Started/Quick-start-guide"

# Check tool status
./b44 stats
```

## When to Use This Tool

**Use when user mentions:**
- Base44 (any variation)
- SSO / Single Sign-On
- Authentication / Login
- Payment gateway / Stripe
- Integration / API
- Webhook / Backend
- Template / Design

## Command Reference

| Command | Purpose | Example |
|---------|---------|---------|
| `./b44 search "query"` | Search documentation | `./b44 search "authentication"` |
| `./b44 search "query" --section Section` | Search with filter | `./b44 search "Google" --section Integrations` |
| `./b44 get "/path"` | Get specific page | `./b44 get "/Getting-Started/Quick-start-guide"` |
| `./b44 stats` | Tool status | Check database stats |
| `./b44 scrape` | Update docs | Refresh documentation |

## Documentation Sections

The Base44 docs include these sections:

- **Account & Billing** - Plans, credits, workspace management
- **Building Your App** - AI agents, chat modes, automations, design
- **Community & Support** - Troubleshooting, support, privacy
- **Developers** - CLI, SDK, API reference, code editor
- **Enterprise** - SSO, workspace domains, app visibility
- **Getting Started** - Quick start, prompts, templates, partners
- **Integrations** - AI, Airtable, Slack, Stripe, Zapier, etc.
- **Performance & SEO** - App optimization, search visibility
- **Setting Up Your App** - Access, login, security, domains

## Best Response Pattern

### 1. Search First
```bash
./b44 search "Google login setup"
```

### 2. Get Details If Needed
```bash
./b44 get "/Setting-up-your-app/Setting-up-SSO"
```

### 3. Provide Complete Answers
- Extract key steps/information
- Format as clear, actionable instructions
- Include documentation URL for reference

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `./b44: command not found` | Run `chmod +x b44` |
| No search results | Try broader terms or run `./b44 scrape` |
| Empty database | Run `./b44 scrape` to populate |

## Success Metrics

You're using the tool effectively when:
- User gets specific, accurate Base44 information
- You provide step-by-step instructions
- Documentation URLs are included
- User doesn't need to manually browse Base44 docs
