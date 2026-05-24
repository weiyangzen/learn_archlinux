## CHUNK Notes — `sources/desktop/gnome-control-center/po/ka.po` (bytes 0–262144)

### Purpose
This chunk is the beginning of the Georgian (`ka`) gettext catalog for GNOME Control Center (`gnome-control-center`).  
It maps English UI/source strings (`msgid`) to Georgian translations (`msgstr`) across many Settings panels (Applications, Display, Network, Privacy, Power, Printers, etc.).

### Important symbols / configuration
- PO header metadata is present and current:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-12`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.desktop.in` locations, enabling traceability to UI/code origin.
- Format-sensitive entries appear:
  - `#, c-format` strings with `%s`, `%d`, `%u`, `%1$s` placeholders.
  - Pluralized entries with `msgid_plural` and `msgstr[0]/msgstr[1]`.
  - Context-specific entries with `msgctxt`.
- UI mnemonic markers (`_`) and markup-bearing strings (`<a href=...>`, `&amp;`) are included and must be preserved correctly.
- Search keyword entries in desktop files use semicolon-delimited tokens; delimiter semantics matter.

### Dependencies
- Depends on GNU gettext PO workflow (template extraction, translation catalog compilation/use at runtime).
- Functionally coupled to GNOME Control Center modules referenced by paths in comments (`panels/*`, `shell/*`, `global-shortcuts-provider/*`).
- Translation correctness depends on source-string stability and placeholder/markup compatibility in upstream code.

### Integration role
- Serves as the Georgian localization layer for GNOME Settings UI text and action labels.
- Cross-cuts nearly all major settings domains, so breakage here affects broad user-facing UX (navigation labels, dialogs, warnings, button actions, accessibility/security wording).

### Risks observed in this chunk
- Placeholder/mnemonic risk: translated strings must keep format specifiers and shortcut underscores aligned with source behavior.
- Markup/entity risk: HTML-like links and `&amp;` require exact structural preservation.
- Plural risk: `msgstr[0]/[1]` consistency must match Georgian plural rule declared in header.
- Terminology consistency risk across panels (network/security/power/privacy vocabulary appears extensive and repeated).
- Search discoverability risk if semicolon keyword strings are malformed or over-localized incorrectly.

### Study notes for continuation
- Next-pass review should prioritize:
  1. `c-format` placeholder parity checks.
  2. Mnemonic collision/missing-underscore checks in common dialogs.
  3. Plural coverage and grammatical validation for count-based strings.
  4. Markup/link safety in rich-text help messages.
  5. Consistency audit of repeated technical terms (VPN, proxy, hotspot, secure boot, permissions).
