# Optional MCP server spec — ghost-bus-foi (read-only)

Purpose: let MCP-capable assistants (Claude, etc.) query the archive with tools instead of scraping. Static JSON + llms.txt cover most users; MCP is phase 2, only if demand.

## Design
- Transport: stdio local server (npx/uvx) first; hosted HTTP only if needed (auth, rate-limit, cost).
- Data source: fetch `https://sumoward.github.io/dublin-ghost-buses/data/*.json` at startup, cache with ETag; fall back to bundled snapshot. No secrets, no writes.
- Every tool returns citations (file path, FOI ref, blob URL) alongside data.

## Tools
- `list_cases()` → data/cases.json
- `get_case(ref)` → one case + source_files
- `search_timeline(query, from?, to?)` → matching events
- `get_findings()` / `get_complaints()` → aggregates with provenance
- `search_archive(query)` → GitHub code search API (unauthenticated, rate-limited) over sumoward/dublin-ghost-buses, markdown/text only; warn PDFs/XLSX not indexed
- `get_document(path)` → raw markdown/text file, size-capped, path allowlisted to repo

## Guardrails
Read-only; no issue/PR creation; respect redactions; label campaign findings vs NTA records; surface known gaps (0076 bundle absent, Q2 2024 omitted); include as_of in every response.

## Publish options
npm `@sumoward/ghost-bus-foi-mcp` or PyPI `ghost-bus-foi-mcp`, listed in MCP registries with llms.txt link. Requires Brian approval + name/licence decision (MIT code, CC BY data).
