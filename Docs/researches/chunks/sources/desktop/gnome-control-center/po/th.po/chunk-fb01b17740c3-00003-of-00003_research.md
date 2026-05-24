## `sources/desktop/gnome-control-center/po/th.po` (chunk `00003/00003`)

### Purpose
This chunk is the tail of the Thai gettext catalog for GNOME Control Center, and is dominated by **obsolete entries** (`#~ msgid` / `#~ msgstr`). It preserves historical UI strings and translations that are no longer active in current templates.

### Important symbols and configuration
- `#~`: marks removed/obsolete translation units.
- `msgctxt`: disambiguates same source text by UI context (for example lock screen, Wi‑Fi hotspot, password hints).
- `c-format`: entries with runtime placeholders (`%s`, `%u`, `%.0lf%%`) that must stay format-compatible.
- `msgid_plural` + indexed `msgstr[n]`: pluralization handling is present in obsolete form.
- `#, fuzzy`: marks uncertain/outdated translation quality.
- Embedded markup appears (`<b>...</b>`, escaped `&amp;`) and must remain syntactically valid when active.

### Dependencies
- GNU gettext PO tooling and GNOME i18n pipeline (string extraction/merge/compile).
- Runtime components implied by strings: NetworkManager, FirewallD, printer stack, accessibility, power, sharing, security panels.
- UI search keywords are localized via semicolon-separated term lists in `msgstr`.

### Integration role
Even though most entries here are obsolete, this file serves as Thai localization history for GNOME Control Center. During catalog merges, translators can reuse these archived strings if msgids reappear, reducing re-translation effort and preserving terminology consistency.

### Risks
- Placeholder mismatch risk if obsolete translations are reactivated without validation (`%s/%u/float` patterns).
- Markup/escaping risk (`<b>`, entities) if copied back incorrectly.
- Terminology drift across old/new UI concepts (for example hotspot, parental controls, secure boot/security checks).
- Presence of garbled leading character (`�`) suggests possible encoding/artifact noise in this slice; verify file encoding and surrounding lines in full source.

### Study notes
- Because this is only chunk 3, metadata/header fields (charset, plural rules, revision info) are not visible here and should be checked in earlier chunks.
- For quality review, prioritize:
  - obsolete entries with `c-format`,
  - `fuzzy` entries,
  - long security/account strings with nuanced meaning,
  - keyword lists used for settings search discoverability.
