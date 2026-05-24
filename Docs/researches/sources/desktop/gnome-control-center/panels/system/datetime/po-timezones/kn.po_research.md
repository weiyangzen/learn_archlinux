# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/kn.po

Source group: `group-010110-17e17b6d2215`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/kn.po`

- **Purpose**: Kannada localization of timezone identifiers and descriptive timezone comments used by GNOME Date/Time UI.
- **Important symbols/config**:
  - Standard gettext PO header (`Project-Id-Version`, `POT-Creation-Date: 2010-08-16`, `PO-Revision-Date: 2010-12-07`).
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - `msgid` entries map timezone IDs and helper labels (from `timezones.h`) to Kannada `msgstr`.
- **Dependencies**:
  - Gettext PO tooling.
  - Upstream timezone string source (`timezones.h`/tzdata-derived identifiers).
  - GNOME control-center datetime panel i18n loader.
- **Integration role**: Provides localized display strings in timezone picker/search lists; comments like “most locations” and regional hints improve disambiguation.
- **Risks**:
  - Data is old (2010); may miss modern timezone naming/political changes.
  - Some transliterations look inconsistent/possibly inaccurate; may reduce user trust.
  - Header has `Language:` empty, which can cause weaker tooling metadata quality.
- **Study notes**:
  - High translation coverage (nearly all shown entries filled).
  - Contains legacy aliases (`Asia/Calcutta`, `America/Atka`, etc.), indicating compatibility with historical tz IDs.

---

### FILE: `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ko.po`

- **Purpose**: Korean localization of the same timezone catalog for GNOME datetime UI.
- **Important symbols/config**:
  - Header includes `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`, and 2010 revision metadata.
  - Pattern: many entries transliterate Korean + original Latin name in parentheses.
  - Includes both timezone IDs and explanatory region comments.
- **Dependencies**:
  - Same gettext + GNOME i18n path.
  - Same `timezones.h` source linkage via `#:` references.
- **Integration role**: Korean-facing timezone labels, often with bilingual clarity (Korean + English place name).
- **Risks**:
  - Multiple apparent translation/data-quality issues (example: `America/Matamoros` mapped to “마나우스(Manaus)”; `America/Ojinaga` also mistrendered).
  - Inconsistent spacing/trailing whitespace and style may affect QA/linting.
  - Stale timezone vocabulary (legacy IDs retained).
- **Study notes**:
  - Coverage is high, but quality is uneven; this file likely needs targeted QA rather than bulk completion.
  - Good candidate for automated checks: duplicate `msgstr`, obvious city mismatch, and alias consistency.

---

### FILE: `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ku.po`

- **Purpose**: Intended Kurdish localization file for timezone strings, but effectively a template/untranslated placeholder.
- **Important symbols/config**:
  - Header is weak/outdated: `Project-Id-Version: PACKAGE VERSION`, `Last-Translator: Automatically generated`, `Language-Team: none`, empty `Language`.
  - `Content-Type: text/plain; charset=ASCII` (unusual for real localized text).
  - All shown `msgstr` are empty.
- **Dependencies**:
  - Same gettext ingestion path; currently relies on fallback behavior because no translations are present.
- **Integration role**: Currently functions as an untranslated catalog; UI likely falls back to source English timezone strings.
- **Risks**:
  - No localization value delivered for Kurdish users.
  - Metadata age mismatch (`PO-Revision-Date: 2002` vs POT 2010) signals maintenance gap.
  - ASCII charset blocks proper Kurdish script adoption unless header is updated.
- **Study notes**:
  - Treat as bootstrap file needing full localization pass.
  - First remediation steps: set correct language metadata, UTF-8 charset, then prioritize high-traffic timezone entries/comments.

