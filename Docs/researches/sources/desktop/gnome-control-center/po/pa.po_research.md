# Research: sources/desktop/gnome-control-center/po/pa.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/pa.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/pa.po/chunk-f2b74e5cf0ba-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/pa.po/chunk-f2b74e5cf0ba-00002-of-00003_research.md` |
| 3 | 524288-676946 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/pa.po/chunk-f2b74e5cf0ba-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2b74e5cf0ba-00001-of-00003`

## `sources/desktop/gnome-control-center/po/pa.po` (chunk `00001/00003`)

### Purpose
Punjabi (`pa`) gettext catalog for GNOME Control Center UI text. This chunk covers a large cross-panel surface (Apps, Appearance, Bluetooth, Color, Display, Keyboard, Mouse, Network, Notifications, Online Accounts, Power, Printers, Privacy, Search, Sharing, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Language: pa`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2025-03-13`
  - `PO-Revision-Date: 2025-03-14`
- Core gettext structures in heavy use:
  - `msgid` / `msgstr`
  - `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - `msgctxt` for disambiguation
  - `#, c-format` for runtime format strings
- Source mapping lines `#:` bind each message to C/UI/XML/desktop files.
- Translator comments include strict rules (notably search keywords needing semicolon-separated lists ending with `;`).

### Dependencies
- GNU gettext pipeline (`xgettext`/`msgfmt`/runtime lookup).
- GNOME Control Center modules consuming these keys from:
  - `.c` sources (runtime dialogs/messages)
  - `.ui` (GtkBuilder labels/buttons)
  - `.desktop.in` and `.xml.in` (panel metadata, shortcuts, search terms).
- Correct rendering depends on GTK mnemonic parsing (`_`) and Pango/markup handling.

### Integration role
This file is the Punjabi localization layer for Settings. It does not implement logic; it localizes strings emitted by many independent panels, so breakage here propagates broadly across system settings UX.

### Risks observed in this chunk
- Format-string safety risk: `%s/%d/%u/%1$s` must match exactly between `msgid` and `msgstr`.
- Markup integrity risk: tags like `<b>…</b>`, `<a href="…">…</a>`, and entities (`&amp;`) must remain valid.
- Mnemonic/accelerator risk: `_` placement changes keyboard shortcuts and can conflict.
- Plural correctness risk: Punjabi plural forms must align with `msgid_plural` usage.
- Search keyword quality risk: keyword lists in `.desktop` strings must preserve semicolon syntax.
- Chunk boundary risk: this partial view ends mid-entry (`"_F…"`), so completeness/parseability of trailing entries cannot be assessed from this chunk alone.

### Study notes
- Prioritize lint checks: `msgfmt --check --check-format` and PO QA for placeholders/markup.
- When reviewing future chunks, track consistency of key terminology (permissions, security, network) across panels.
- Treat translator comments as functional constraints, not just documentation.

### Chunk 2: `chunk-f2b74e5cf0ba-00002-of-00003`

## `sources/desktop/gnome-control-center/po/pa.po` (chunk `00002/00003`)

**Purpose**
- Punjabi (`pa`) localization catalog for GNOME Control Center.
- This chunk covers many panels: Sharing, Sound, System (About/Date & Time/Region/Remote Desktop/SSH/Users), Universal Access, Wacom, Wellbeing, WWAN, and Shell/app metadata/help.

**Important symbols/configuration**
- Core gettext units: `msgid` → `msgstr`.
- Context-sensitive keys via `msgctxt` (for disambiguation like `volume`, `Network mode`, weekday abbreviations).
- Plural handling via `msgid_plural` with `msgstr[0]`/`msgstr[1]`.
- Format-sensitive entries marked `#, c-format` (must preserve `%s`, `%d`, `%u`, etc.).
- Keyboard accelerators via underscores in labels (e.g. `_Copy`, `_Password`).
- Search keyword entries explicitly requiring semicolon-delimited format (translator comments warn not to alter delimiter rules).

**Dependencies**
- Depends on gettext toolchain and GNOME build/install i18n flow (`.po` → `.mo`).
- Tied to source/UI IDs from C and GtkBuilder files (`#: panels/...c`, `...ui`, `.desktop.in`, policy/appdata/gschema files).
- Runtime dependency is GNOME Settings panel code consuming translated strings.

**Integration role**
- Supplies user-visible Punjabi text across panel UIs, auth dialogs, accessibility labels, shell menu/help, and command-line help.
- Includes policy/auth prompts, so translation quality directly affects security/permission comprehension.
- Includes old/obsolete entries (`#~ ...`) used as translation history, not active runtime strings.

**Risks observed in this chunk**
- Placeholder/format drift risk (`%s/%d/%u`, plural counts) can break rendering or show wrong values.
- Accelerator collisions risk (duplicate mnemonic underscores in same dialog).
- Terminology consistency risk across related features (remote login, sharing, security prompts).
- Possible semantic mismatch in some WWAN mode translations (example strings around `2G, 4G, 5G` appear to mention `3G` in Punjabi text), worth targeted QA.
- This is a partial chunk; header metadata (e.g., `Plural-Forms`) is not visible here, so plural-rule correctness cannot be fully validated from this slice alone.

**Study notes**
- Prioritize QA on: `c-format` entries, auth/policy messages, and search-term token lists.
- Run `msgfmt --check` and mnemonic collision checks against full file.
- Review obsolete (`#~`) strings only for migration context, not for runtime behavior.

### Chunk 3: `chunk-f2b74e5cf0ba-00003-of-00003`

### CHUNK `chunk-f2b74e5cf0ba-00003-of-00003`  
**Source:** `sources/desktop/gnome-control-center/po/pa.po` (bytes `524288-676946`)

**Purpose**
- This chunk is a Punjabi (`pa`) GNU gettext PO segment for GNOME Control Center UI text.
- It is dominated by **obsolete entries** (`#~ msgid` / `#~ msgstr`), preserving older translations no longer active in current catalogs.

**Important symbols / localization structures**
- `#~`: marks deprecated/removed translation units.
- `msgctxt`: disambiguates identical English strings by UI context (e.g., `"notifications"`, `"Sound event"`).
- `msgid_plural` with `msgstr[0]`, `msgstr[1]`: plural handling.
- Format placeholders: `%s`, `%d`, `%i`, `%.0lf%%`, `%a %R` etc. must remain spec-compatible.
- UI accelerator markers `_` and mnemonics in labels (e.g., `_Settings...`).
- Embedded markup and escaped text: `<b>...</b>`, `<span ...>`, `\n`, and option lists.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime i18n loader.
- GNOME/GTK UI code that binds these msgids at runtime.
- Historical references to legacy stacks (GConf, XRandR helpers, old sound/theme tools) show past module dependencies.

**Integration role**
- Acts as localization history and fallback reference for removed GNOME Control Center strings.
- Likely not compiled into active runtime output when obsolete entries are excluded, but useful during translation recovery/merges.

**Risks**
- High maintenance noise: very large obsolete block can hide active translation issues.
- Placeholder/markup drift risk if obsolete strings are reactivated without validation.
- Terminology inconsistency over eras (legacy GNOME 2/early GNOME 3 wording mixed with newer strings).
- Some entries include accessibility/security messaging; stale translations could mislead if restored blindly.

**Study notes**
- For active-locale quality, prioritize non-`#~` entries elsewhere in `pa.po`.
- If cleanup is planned, separate obsolete inventory first, then validate placeholders and mnemonic collisions in active strings.
- This chunk is strong evidence the file preserves long-term translation history, not just current UI surface.
