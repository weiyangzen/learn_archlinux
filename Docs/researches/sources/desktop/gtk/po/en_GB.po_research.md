# Research: sources/desktop/gtk/po/en_GB.po

Source group: `group-010648-1e2e49e8fe7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/en_GB.po`

**Purpose**
- British English locale catalog for GTK/GDK/GSK user-facing strings and diagnostics.
- Maps `msgid` (source English) to `msgstr` (en_GB variants), including spelling/localization differences (`colour`, `licence`, `dialogue`, `minimise`).
- Also localizes keyboard labels, accessibility role/action names, print dialog/UI labels, tool CLI messages, and backend/runtime errors.

**Important symbols/configuration**
- PO header metadata drives tooling and merge behavior:
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date` / `PO-Revision-Date`
- Uses gettext features heavily:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `printing option`)
  - `msgid_plural` + indexed `msgstr[n]`
  - `#, c-format` entries with printf placeholders requiring strict placeholder parity.
- Source references (`#:`) tie each entry to GTK code paths across platforms (X11, Wayland, Win32, macOS, Android, print backends, inspector, tools).

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `msgmerge`, PO editors like Gtranslator).
- GTK build/localization pipeline consuming `.po` into `.mo`.
- Upstream source string stability in GTK modules and tools; this file tracks those msgids.

**Integration role**
- Acts as the locale layer for en_GB in runtime UI, error reporting, accessibility text, printing workflows, and developer tools.
- Despite being “English-to-English,” it is semantically important for regional consistency and policy-compliant wording.

**Risks**
- Placeholder/format drift can break runtime formatting or fail localization checks (`%s`, `%d`, `%p`, positional formats).
- Context-sensitive terms can regress UX/a11y if translated inconsistently across `msgctxt`.
- Large catalog size increases chance of stale/fuzzy entries after upstream string churn.
- Notable anomaly in provided content: `Broadway display type not supported: %sl` appears to have a likely placeholder typo (`%sl`).

**Study notes**
- Run strict validation (`msgfmt --check --check-format`) to catch format/plural/context issues.
- Prioritize review of:
  - `c-format` entries
  - accessibility role/action strings
  - print backend option labels and statuses
  - keyboard label contexts.
- Track terminology consistency list (`colour`, `licence`, `dialogue`, `wastebasket`) to reduce accidental US-English regressions.

