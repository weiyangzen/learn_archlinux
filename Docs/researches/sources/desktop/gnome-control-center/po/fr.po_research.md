# Research: sources/desktop/gnome-control-center/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/fr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/fr.po/chunk-5c8a00a43240-00001-of-00002_research.md` |
| 2 | 262144-351229 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/fr.po/chunk-5c8a00a43240-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5c8a00a43240-00001-of-00002`

## `sources/desktop/gnome-control-center/po/fr.po` (chunk `00001/00002`)

### Purpose
- French gettext catalog for GNOME Control Center UI.
- Maps English source strings (`msgid`) to French (`msgstr`) across many panels (Apps, Background, Bluetooth, Color, Display, Keyboard, Network, Power, Printers, Privacy, System, etc.).
- Serves as localization data only; no runtime logic here.

### Important symbols/configuration
- Header metadata:
  - `Project-Id-Version: gnome-control-center HEAD`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-16`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Core PO constructs used heavily:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]` / `msgstr[1]`
  - `msgctxt` for disambiguation (e.g., security states, calibration quality, keyboard key labels)
  - `#, c-format` markers for `%s`, `%d`, `%u`, `%1$s` formatting safety
- Source references (`#:`) tie strings back to `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in`, policy files.

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and GNOME i18n workflow.
- Runtime consumers:
  - GTK/libadwaita UI files (`.blp`, `.ui`)
  - C code calling gettext macros
  - Desktop metadata (`.desktop.in`, metainfo, policy descriptions).
- Depends on string stability in upstream source files; msgids are keys.

### Integration role
- Central French language layer for Settings app UX.
- Affects:
  - Visible UI labels/dialogs
  - Accessibility and status text
  - Search keywords in `.desktop` entries
  - Error/security/privacy messaging consistency across panels.

### Risks / QA flags seen in this chunk
- Placeholder/plural correctness risk:
  - Example: `%d type removed` singular French appears as English (`"%d types removed"`), likely untranslated.
- Terminology/grammar consistency risk:
  - Example: `Ajouter un raccourcis clavier` (likely should be plural agreement `raccourci`).
  - Example: `...raccourcis globaux suivant` (likely missing plural agreement).
- UX punctuation/mnemonic risk:
  - Some strings include unusual punctuation (e.g., question mark in action label `_Remove All Shortcuts` translation).
- Security/privacy wording quality is high-stakes; mistranslation could mislead user decisions.

### Study notes
- Validate all `c-format` entries for placeholder parity and ordering.
- Run targeted QA on plural entries and recently added panels (global shortcuts, WireGuard, firmware security, remote desktop).
- Compare terminology consistency for key domains: “sandbox”, “permissions”, “hotspot”, “power saver”, “secure boot”.
- Chunk ends mid-entry (`cc-fingerprint-d...`), so fingerprint/user panel coverage is incomplete until chunk 2 is reviewed.

### Chunk 2: `chunk-5c8a00a43240-00002-of-00002`

## CHUNK Notes — `sources/desktop/gnome-control-center/po/fr.po` (bytes `262144-351229`)

### Purpose
French (`fr`) localization data for GNOME Control Center UI strings, covering multiple panels in this chunk: Users, Universal Access, Wacom, Wellbeing, WWAN, shell/app metadata, and GVC audio strings.

### Important symbols/configuration
- Core gettext fields:
  - `msgid` (source English), `msgstr` (French translation)
  - `msgctxt` for disambiguation (e.g., `"Fingerprint enroll state"`, `"cursor size"`, `"shortcuts dialog"`)
  - `msgid_plural` + `msgstr[0]/msgstr[1]` for plural forms
- Format-sensitive flags:
  - `#, c-format` entries require exact placeholder compatibility (`%s`, `%u`, `%d`, `%ld`, positional `%1$u`)
- UI behavior markers embedded in text:
  - Mnemonics via `_` (e.g., `_Delete All`, `_Visual Alerts`)
  - Search keyword lists requiring semicolon rules in `.desktop.in` comments
- Obsolete history:
  - Many `#~` entries show deprecated/removed UI strings retained for translator history.

### Dependencies and integration role
- `#:` references tie each string to concrete source files (`.c`, `.blp`, `.desktop.in`, `.gschema.xml`, `.metainfo.xml`).
- This PO chunk is a runtime dependency for localized GNOME Settings UX via gettext catalogs.
- Strong coupling to:
  - Panel-specific UI logic (users/fingerprint/password, accessibility toggles, WWAN modem/SIM flows, Wacom mappings, wellbeing charts)
  - Shell CLI/help/about text and metadata/search discoverability.

### Risks
- Placeholder mismatch risk in `c-format` strings (can break output or crash formatting paths).
- Mnemonic collisions/invalid underscore placement can degrade keyboard navigation.
- Semantic drift risk in security-sensitive or action-critical strings:
  - fingerprint enrollment/deletion, password errors, SIM PIN/PUK prompts, admin/domain auth.
- Pluralization and count grammar errors (`try/tries`, outputs/inputs, character limits) can produce incorrect UX.
- Search-term translations may reduce panel discoverability if semicolon format or intent shifts.
- Obsolete `#~` strings can cause confusion during maintenance if reintroduced without review.

### Study notes
- This chunk is a broad cross-panel slice, not one feature; treat it as integration-level localization coverage.
- High-value audit targets:
  1. `c-format` entries with positional args and plurals.
  2. Authentication/network error wording consistency (Users + WWAN).
  3. Accessibility terminology consistency (Seeing/Hearing/Typing/Zoom).
  4. `.desktop` search keyword quality and delimiter correctness.
- Presence of translator comments (e.g., “Do NOT translate semicolons”) indicates strict non-linguistic constraints that must be preserved.
