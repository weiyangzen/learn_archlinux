# Research: sources/arch-packaging/aurweb/static/js/copy.js

## Purpose
Adds click-to-copy behavior for elements marked with `.copy`.

## Important Symbols / Config
- DOMContentLoaded hook scans `document.querySelectorAll('.copy')`.
- Click handler calls `e.preventDefault()` and copies `e.target.text` to clipboard via `navigator.clipboard.writeText(...)`.

## Dependencies
- Clipboard API (`navigator.clipboard`) requiring secure context and permission model.
- HTML elements expected to carry visible text to copy.

## Integration Role
Provides lightweight UX helper for copying identifiers/commands from page content without additional UI components.

## Risks
- Uses `e.target.text`; nested elements can copy child text only, not full `.copy` element content.
- No success/failure handling for clipboard promise rejection.
- Always prevents default click action, possibly suppressing expected link behavior if `.copy` is applied broadly.

## Study Notes
- Candidate hardening: use `el.textContent.trim()` via bound element instead of event target.
- No debounce or selection feedback; UX remains silent by design.
