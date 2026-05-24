# Research: sources/desktop/gnome-control-center/po/cs.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/cs.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/cs.po/chunk-11ae42d9be1f-00001-of-00002_research.md` |
| 2 | 262144-386364 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/cs.po/chunk-11ae42d9be1f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-11ae42d9be1f-00001-of-00002`

## `sources/desktop/gnome-control-center/po/cs.po` (chunk `11ae42d9be1f`, bytes `0-262144`)
### Purpose
Czech (`cs`) gettext translation catalog for GNOME Control Center UI.  
This chunk contains the file header plus a large body of `msgid`/`msgstr` pairs covering many panels (Apps, Display, Network, Privacy, Power, Printers, Users, etc.).

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-04-30`
  - `PO-Revision-Date: 2026-05-02`
  - `Language: cs`
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
- Translation constructs used heavily:
  - `msgctxt` for disambiguation (e.g., “Search”, “None”, rotation labels).
  - plural blocks: `msgid` + `msgid_plural` + `msgstr[0..2]`.
  - formatting flags like `#, c-format`, `#, no-c-format`.
  - workflow flags `#, fuzzy` present on some entries (needs review before release).
- Mnemonic markers (`_`) and inline markup (`<b>`, `<a href=...>`) appear throughout and must be preserved correctly.
- Source mapping comments (`#:`) tie strings to concrete UI definitions in `.blp`, `.ui`, `.c`, `.desktop.in`, `.policy.in`.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GNOME i18n pipeline.
- Depends on upstream template (`.pot`) generated from GNOME Control Center source files.
- Runtime dependency: locale selection + gettext lookup in GNOME/GLib stack.

### Integration role
- Provides localized UI text for virtually all control-center modules in Czech.
- This file is compiled into `.mo` and loaded at runtime; source references indicate broad cross-module impact.
- Because this chunk spans core settings domains (security, networking, remote access, power, users), translation quality directly affects high-stakes user actions.

### Risks
- `fuzzy` entries can ship stale/inaccurate wording if not resolved.
- Placeholder and format-specifier mismatches (`%s`, `%d`, positional `%1$s`) can cause runtime errors or broken text.
- Mnemonic collisions/invalid underscores may reduce keyboard accessibility.
- Markup corruption (HTML-like links, `<b>`) can break rendering.
- Terminology consistency risk across sensitive areas (security/privacy/networking).
- Chunk is partial (file continues beyond shown end), so completeness cannot be inferred from this view alone.

### Study notes
- High-value QA checks:
  - `msgfmt --check --check-format cs.po`
  - review all `#, fuzzy` entries
  - verify plural correctness for Czech in all pluralized messages
  - verify mnemonic uniqueness within each dialog/panel
- Prioritize manual review for:
  - security/privacy warnings,
  - networking/VPN/WireGuard configuration text,
  - destructive confirmation dialogs (delete/remove/reset).

### Chunk 2: `chunk-11ae42d9be1f-00002-of-00002`

## `sources/desktop/gnome-control-center/po/cs.po` (chunk `chunk-11ae42d9be1f-00002-of-00002`)

### Purpose
Czech (`cs`) gettext catalog entries for GNOME Control Center UI strings.  
This chunk mainly covers panel text for:
- `users`
- `universal-access`
- `wacom`
- `wellbeing`
- `wwan`
- `shell`
- `subprojects/gvc`

It maps English `msgid` values to Czech `msgstr` translations, including plural forms and UI context-specific variants.

### Important symbols / configuration
- `msgctxt`: disambiguates identical source strings by context (e.g., `"Password mode"`, `"cursor size"`, `"shortcuts dialog"`).
- `#, c-format`: entries with format placeholders (`%s`, `%d`, `%u`, `%ld`) requiring strict placeholder preservation.
- Plural handling via `msgid_plural` + `msgstr[0..2]` (Czech plural categories visible in many entries).
- `#, fuzzy`: marks translations needing review (seen in cursor-size / screen-reader-related strings).
- Translator directives in comments:
  - “Do NOT translate semicolons” for search-keyword entries in `.desktop.in`.
- Obsolete strings prefixed with `#~`: historical translations retained but inactive.

### Dependencies
- Depends on gettext/i18n extraction from source files like `.c`, `.blp`, `.desktop.in`, `.gschema.xml`.
- Bound to source-code string contracts:
  - placeholder types/order
  - context keys (`msgctxt`)
  - pluralization rules expected by gettext runtime.
- Indirectly depends on GNOME panel modules represented in file references (users, wwan, etc.).

### Integration role
- Acts as locale data consumed at runtime to render Czech UI in GNOME Settings.
- Enables discoverability/localized search through translated keyword lists in desktop metadata.
- Supports accessibility and system-critical flows (SIM unlock, password errors, account management) by localizing operational and error messages.

### Risks
- `fuzzy` entries can ship with imprecise wording if not reviewed.
- Placeholder mismatch risk in `c-format` strings (can cause runtime formatting issues or broken messages).
- Search-term lists are sensitive to delimiter formatting; semicolon mistakes can break panel search indexing.
- Some terminology consistency issues are visible (e.g., variant wording/casing across similar labels), which can reduce UX clarity.
- Obsolete `#~` blocks increase maintenance noise and can confuse diff reviews.

### Study notes
- Prioritize QA pass on:
  - all `#, fuzzy` entries
  - all `#, c-format` entries
  - pluralized Czech forms in security/account/network error paths.
- Validate keyword-string syntax in `.desktop.in` search terms (ending semicolon, separator integrity).
- For future source-string changes, track high-impact domains first: authentication, SIM/WWAN lock flows, accessibility labels, and wellbeing status/error text.
