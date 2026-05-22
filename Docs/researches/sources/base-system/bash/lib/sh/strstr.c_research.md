# File Research: sources/base-system/bash/lib/sh/strstr.c

## Purpose
Custom high-performance `strstr` fallback from historical GNU sources.

## Important Symbols/Config
- `strstr(const char *phaystack, const char *pneedle)`
- Uses manual scanning/goto-based state transitions.

## Dependencies
- Basic string/types headers only.

## Integration Role
Compatibility implementation when system `strstr` is unavailable/unsuitable.

## Risks
- Readability is low; maintenance changes are error-prone.
- Contains a commented "possible ANSI violation" (`haystack--`) pattern.

## Study Notes
Treat as stable legacy algorithm; avoid refactoring unless backed by thorough test coverage.
