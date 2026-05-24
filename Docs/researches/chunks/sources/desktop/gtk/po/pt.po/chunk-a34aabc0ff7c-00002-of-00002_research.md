## CHUNK Notes — `sources/desktop/gtk/po/pt.po` (bytes 262144–265012)

### Purpose
This chunk is a **Portuguese localization catalog segment** for GTK, and it appears to be mostly (or entirely) **obsolete entries** marked with `#~` (gettext “previous/removed” messages). It preserves historical translations rather than active runtime strings.

### Important Symbols / Configuration
- `#~ msgid` / `#~ msgstr`: Obsolete source/translation pairs retained in `.po`.
- `#~ msgctxt`: Context-qualified obsolete entries (e.g., `"input method menu"`).
- Strings include UI labels and diagnostics such as:
  - Rendering/debug options (`"Show Pixel Cache"`, `"Show Widget Resizes"`, `"Texture Rectangle Extension"`).
  - Printing/status text (`"printer offline"`, `"processing job"`, `"Print to Test Printer"`).
  - Input method names (`"Amharic (EZ+)"`, `"IPA"`, `"Multipress"`).
  - Protocol naming (`"Secure File Transfer Protocol"`).

### Dependencies
- Standard GNU gettext PO tooling and GTK i18n build flow.
- Runtime consumers are GTK components using translated string catalogs; however `#~` entries are typically not compiled into active `.mo` output unless manually restored.

### Integration Role
- Acts as **translation history/backlog** for Portuguese (`pt`) in GTK’s localization source tree.
- Useful for translators when reintroducing or reconciling removed/reworded UI text.
- Not a logic/config source file; no executable behavior defined here.

### Risks
- Obsolete translations can become stale or linguistically inconsistent if reactivated without review.
- Mixed terminology quality is visible in some entries (possible awkward phrasing), which may propagate if copied back into active messages.
- Context typo appears in an obsolete key: `"input menthod menu"` (likely historical source typo), which can hinder exact matching/reuse.

### Study Notes
- If auditing active localization quality, distinguish active entries from `#~` first.
- Track whether equivalent **non-obsolete** `msgid`s exist elsewhere in `pt.po` before reusing these translations.
- For modernization passes, review technical terms (printing, input methods, protocol naming) for current GTK glossary consistency.
