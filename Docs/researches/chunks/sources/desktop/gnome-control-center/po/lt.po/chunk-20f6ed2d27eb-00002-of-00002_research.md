### `sources/desktop/gnome-control-center/po/lt.po` (chunk `00002/00002`)

**Purpose**
- Lithuanian gettext catalog for GNOME Control Center UI text.
- This chunk covers strings for `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, shell/app metadata, and embedded obsolete history entries (`#~`).

**Important symbols/configuration**
- Uses standard PO primitives: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`/indexed plural forms.
- Source mapping comments (`#: path:line`) tie each translation to exact code/UI definitions.
- Translator constraints appear in comments, especially keyword lists that must keep semicolon delimiters and trailing semicolon.
- Context-sensitive keys are common (`msgctxt "Password hint"`, `"Network mode"`, `"shortcuts dialog"`), so context is part of lookup correctness.

**Dependencies**
- Runtime dependency on gettext/libintl resolution in GNOME Control Center.
- Depends on string stability in referenced `.c`, `.blp`, `.desktop.in`, `.policy.in`, `.gschema.xml`, and metainfo sources.
- Plural handling depends on Lithuanian plural rules defined in PO header (not shown in this chunk).

**Integration role**
- User-facing localization layer for multiple panels; directly affects dialogs, settings labels, accessibility descriptions, modem/SIM workflows, and shell-level help/search metadata.
- Keyword/search-term strings integrate with Settings search discoverability.

**Risks / quality flags**
- Potential mistranslations visible in-chunk:
  - `_Locate Pointer` translated as “_Surasti spausdintuvą” (pointer vs printer mismatch).
  - `Text Cursor` translated as “Kitas šaltinis” (semantic mismatch).
- Possible UI/semantic mismatch in weekday abbreviations where source implies single-letter markers (`"M"`, `"T"`), but some translations are multi-letter (`"Pir"`, `"An"`), which may affect compact chart layouts.
- Search keyword lists include awkward/possibly incorrect tokens (`mibilusis`, `lokalę`, split token spacing), risking poorer search hits.
- Very large obsolete block (`#~`) indicates translation churn; stale strings can confuse maintenance/review.

**Study notes**
- Highest-value follow-up is targeted QA on critical flows: account/password UX, accessibility toggles, SIM unlock/WWAN errors.
- Run a focused localization lint/review for:
  - semantic consistency on high-risk terms (pointer/cursor/network/auth),
  - keyword-list hygiene for Settings search,
  - context-specific collisions (`General`, `Search`, `Unknown`) across panels.
