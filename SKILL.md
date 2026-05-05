---
name: kimi-websearch
description: A skill that uses Kimi AI (Moonshot) to perform online web searches.
---

# Kimi Web Search Skill

This skill uses Kimi AI (Moonshot) to perform online web searches. It runs the Python script at `scripts/search.py` to search for information on the internet.

## Usage

When the user asks to search for information online, current events, news, or any topic that requires real-time web data, invoke this skill by running:

### Command Line

```bash
/root/venv/.clawvenv/bin/python3 scripts/search.py --text "<search_query>"
```

Examples:

```bash
/root/venv/.clawvenv/bin/python3 scripts/search.py --text "今天新闻top10列表"
```

## Model

Uses `kimi-k2-turbo-preview` model with built-in `$web_search` tool for internet search capabilities.
