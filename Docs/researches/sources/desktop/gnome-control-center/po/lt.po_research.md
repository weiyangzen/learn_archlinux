# Research: sources/desktop/gnome-control-center/po/lt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/lt.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/lt.po/chunk-20f6ed2d27eb-00001-of-00002_research.md` |
| 2 | 262144-426977 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/lt.po/chunk-20f6ed2d27eb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-20f6ed2d27eb-00001-of-00002`

## CHUNK Notes — `sources/desktop/gnome-control-center/po/lt.po` (bytes 0–262144)

- **Purpose**: Lithuanian (`Language: lt`) gettext catalog for GNOME Control Center UI text. It localizes labels, dialogs, errors, tooltips, desktop metadata keywords, and permission/security wording across many panels (Apps, Network, Privacy, Power, Printers, etc.).
- **Chunk Scope**: This is a **partial file view** (chunk 1 of 2). It contains header metadata plus a large body of `msgid`/`msgstr` pairs and source references; it ends mid-entry (`cc-user-page.c`), so full-file completeness cannot be assessed here.

- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language-Team`, encoding UTF-8.
  - `Plural-Forms: nplurals=3; ...` is critical for Lithuanian plural logic; many entries use `msgid_plural` with `msgstr[0..2]`.
  - Context-sensitive keys via `msgctxt` (e.g., `Calibration quality`, `Wifi security`, `Power profile`) prevent collisions of same English source text in different UI contexts.
  - Many strings include formatting/markup constraints: `%s`, `%d`, `%u`, `%1$s`, `%2$s`, `<b>...</b>`, `<a href=...>`, escaped entities (`&amp;`), and mnemonic underscores (`_Cancel`, `_Apply`).

- **Dependencies**:
  - Consumes source extraction output from `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in`, and policy files.
  - Runtime dependency on GNOME i18n/gettext loading for locale `lt`.
  - Build/QA dependency on gettext tools (`msgfmt`/merge/update flow) to validate placeholders, plural indices, and syntax.

- **Integration role**:
  - Acts as the locale layer between upstream GNOME Control Center code and Lithuanian users.
  - Cross-panel consistency is important because shared terms recur globally (`Disabled`, `Settings`, `Unknown`, etc.) and affect discoverability/search keywords in `.desktop` metadata.
  - Supports accessibility/usability by localizing onboarding/help/error messaging across system-critical flows (network auth, firmware security, remote desktop, user account management).

- **Risks observed in this chunk**:
  - **Placeholder/markup breakage risk**: Incorrect `%` specifiers, HTML tags, or entity handling can cause runtime format errors or broken UI text.
  - **Mnemonic collision risk**: Underscore accelerators may conflict within the same dialog in translation.
  - **Terminology drift risk**: Same concepts appear with variants; inconsistency can confuse users.
  - **Quality drift risk**: Large catalog size and many contributors over years increase chance of typos/grammar issues.
  - **Partial-view risk**: Since this is chunked, duplicate/conflicting entries later in file cannot be verified yet.

- **Study notes / follow-up checks**:
  - Run strict validation on the full file: placeholder parity, plural completeness, and syntax checks.
  - Review accelerator uniqueness per dialog-heavy sections (Network, Users, Privacy, Printers).
  - Do a terminology pass for high-impact domains (security/privacy/power/network) to keep consistent Lithuanian phrasing.
  - After chunk 2 review, reconcile any repeated msgids and confirm no regressions introduced near file end.

### Chunk 2: `chunk-20f6ed2d27eb-00002-of-00002`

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
