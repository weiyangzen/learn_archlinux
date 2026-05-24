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
