# Research: sources/desktop/gnome-control-center/po/ru.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ru.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ru.po/chunk-c08e6f65a716-00001-of-00002_research.md` |
| 2 | 262144-465092 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ru.po/chunk-c08e6f65a716-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c08e6f65a716-00001-of-00002`

## `sources/desktop/gnome-control-center/po/ru.po` (chunk `c08e6f65a716-00001-of-00002`)

**Purpose**
- Russian localization catalog for GNOME Control Center UI text.
- Maps English `msgid` strings to Russian `msgstr` across many settings panels (Apps, Display, Network, Privacy, Power, Printers, etc.).

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2026-02-09`
  - `PO-Revision-Date: 2026-02-09`
  - `Language: ru`
  - `Plural-Forms: nplurals=3; ...` (critical for Russian inflection)
- Localization constructs used heavily:
  - `msgctxt` for disambiguation (same English term, different meaning)
  - `msgid_plural` + indexed `msgstr[0..2]`
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%.2lf`, `%1$s` style positional args
  - Mnemonics via `_` prefixes in labels (`_Cancel`, `_Add`, etc.)
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in` files; this ties each string to exact UI/components.

**Dependencies**
- GNU gettext PO tooling and runtime i18n loading.
- GNOME Control Center build/extraction pipeline (POT generation from C/UI/XML/desktop sources).
- UI frameworks consuming translated strings (GTK/Libadwaita, desktop metadata search keywords).

**Integration role**
- Central RU language layer for Settings app UX, including:
  - Core UI actions and dialogs
  - Permission/security explanations
  - Device/network/power/printer status messages
  - Search keywords in `.desktop.in` entries
- Ensures consistent terminology across modules and panels.

**Risks**
- Placeholder mismatch risk in `c-format` strings (ordering/type/count errors can break runtime output).
- Mnemonic collisions/invalid underscores can reduce keyboard accessibility.
- Plural-form misuse can produce grammatically wrong counts.
- Markup-bearing strings (`<a href=...>`, `<b>...`) must preserve tags exactly.
- Search keyword entries require semicolon rules; malformed lists degrade discoverability.
- Security/privacy wording accuracy is sensitive (firmware/security/thunderbolt diagnostics).

**Study notes**
- This chunk is a **partial** file view (first half); verify completion against chunk 2 before final conclusions.
- Prioritize audit of:
  - `#, c-format` entries
  - `msgid_plural` groups
  - Context-specific duplicates (`None`, `Disabled`, `Search`, etc.)
  - Strings with XML/HTML markup and accelerator underscores.

### Chunk 2: `chunk-c08e6f65a716-00002-of-00002`

## `sources/desktop/gnome-control-center/po/ru.po` (chunk `00002-of-00002`)

**Purpose**
- Russian localization catalog for GNOME Control Center UI text.
- This chunk covers a large cross-panel surface: System/About, Date & Time, Region & Language, Remote Desktop, SSH, Users, Universal Access, Wacom, Wellbeing, WWAN, shell/app metadata, and audio subproject strings.

**Important symbols / configuration**
- Core gettext units: `msgid` → `msgstr`, with source refs (`#: path:line`) tying strings to `.blp`, `.c`, `.desktop.in`, `.policy`, `.gschema`.
- Context-sensitive translations via `msgctxt` (for ambiguous labels like network/windowing/accessibility terms).
- Plural handling via `msgid_plural` + `msgstr[0..2]` (Russian plural categories are actively used).
- Format-sensitive entries marked `#, c-format` with placeholders (`%s`, `%d`, `%u`) and date/time specifiers (`%R`, `%B`, etc.).
- UI accelerator markers (`_`) and desktop search keyword lists with required semicolon format.
- Obsolete history retained as `#~` entries, showing removed/renamed UX copy.

**Dependencies**
- Gettext/i18n pipeline (`msgfmt`, runtime gettext lookup).
- GNOME Control Center panels and shell metadata consumers.
- External integration surfaces visible in strings: Polkit auth prompts, remote desktop/RDP, SSH, realmd/domain join, fingerprint stack, WWAN/modem flows.

**Integration role**
- Acts as the Russian language layer for most end-user and admin/security-sensitive interactions in Settings.
- Supports discoverability (desktop search keywords), accessibility copy, and operational status/errors across many subsystems.

**Risks**
- Placeholder or format mismatch can cause runtime formatting bugs/crashes in localized paths.
- Accelerator (`_`) conflicts or missing markers degrade keyboard navigation.
- Terminology drift across related panels (e.g., remote login/desktop, security/auth flows) can confuse users.
- Security-critical prompts (PIN/PUK/password/domain auth) need exact, unambiguous wording.
- Stale `#~` entries indicate churn; accidental reuse/regression risk during updates.

**Study notes**
- Use source refs to trace high-impact strings back to module owners quickly.
- Validate with strict checks (`msgfmt -c`) after edits to catch placeholder/plural issues early.
- Prioritize review of c-format, auth/error, and semicolon-delimited keyword entries in future localization passes.
