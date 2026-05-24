# Research: sources/desktop/gnome-control-center/po/gd.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/gd.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/gd.po/chunk-3c0b2d8e39c5-00001-of-00002_research.md` |
| 2 | 262144-318072 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/gd.po/chunk-3c0b2d8e39c5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3c0b2d8e39c5-00001-of-00002`

## Chunk Notes: `sources/desktop/gnome-control-center/po/gd.po` (bytes 0–262144)

### Purpose
- GNU gettext PO catalog for Scottish Gaelic (`Language: gd`) localization of GNOME Control Center UI strings.
- Maps English `msgid` text from many panels (`applications`, `network`, `power`, `users`, etc.) to Gaelic `msgstr`.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: gnome-control-center`
  - `POT-Creation-Date: 2022-04-07`
  - `PO-Revision-Date: 2018-02-26` (older than POT)
  - `Plural-Forms: nplurals=4; ...` (Gaelic plural logic with 4 forms)
- Translation control markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - `msgctxt` disambiguates same source text in different contexts.
  - `msgid_plural` with `msgstr[0..3]` implements Gaelic plural handling.
- Source references (`#:`) tie each string to C/UI/desktop files in the codebase.

### Dependencies
- Gettext toolchain (`xgettext`, `msgfmt`, runtime `libintl`) and GNOME localization pipeline.
- Upstream source strings from `gnome-control-center` C files, `.ui` files, and `.desktop.in` files.

### Integration Role
- Compiled into `.mo` and loaded when system/user locale is Gaelic.
- Affects visible text in Settings panels, permissions dialogs, accessibility, networking, power, printing, etc.
- Missing or fuzzy entries typically fall back to English, creating mixed-language UI.

### Risks
- Large number of `fuzzy` and empty `msgstr` entries suggests incomplete/stale translation coverage.
- Security/privacy-sensitive strings (permissions, remote access, lock screen, diagnostics) may be mistranslated or untranslated.
- Header dates indicate potential drift from current upstream terminology/features.
- Chunk ends mid-entry (`"Own Number" -> "m`), so this is an incomplete file view; final validation requires full file.

### Study Notes
- In next chunk, verify PO structural completeness (no broken entries at boundaries).
- Run `msgfmt --check` on full file to catch syntax/plural-format issues.
- Audit fuzzy/untranslated entries in critical UX paths first: permissions, account auth, network security, remote desktop/login.

### Chunk 2: `chunk-3c0b2d8e39c5-00002-of-00002`

## `sources/desktop/gnome-control-center/po/gd.po` (chunk `3c0b2d8e39c5-00002-of-00002`)

- **Purpose**: Gaelic (`gd`) gettext catalog entries for GNOME Control Center UI text, especially WWAN/mobile-network flows, shell/app metadata, and some mixer strings.
- **Important symbols/configuration**:
  - `msgid`/`msgstr` pairs, many with empty `msgstr` (untranslated in this chunk).
  - `#, fuzzy` marks uncertain/outdated translations that need reviewer confirmation.
  - `msgctxt` disambiguates identical source strings (for example `Unknown` under `Network mode`).
  - Plural handling via `msgid_plural` + `msgstr[0..3]`, indicating 4 plural forms are in use for Gaelic.
  - `#~` obsolete entries are retained history, not active runtime translations.
  - Translator constraints appear in comments (for search terms: keep semicolons, trailing semicolon).
- **Dependencies**:
  - GNU gettext toolchain and `.po` compilation to `.mo`.
  - GNOME Control Center source/UI files referenced by `#:` (WWAN C files, `.ui`, shell `.xml/.desktop/.gschema`, mixer subproject).
- **Integration role**:
  - Supplies localized strings for WWAN UI states (SIM lock/unlock, PIN/PUK errors, network mode choices, roaming/data toggles), shell menus/help text, appdata descriptions, and panel discovery search terms.
  - Directly affects user-visible wording and discoverability in GNOME Settings.
- **Risks in this chunk**:
  - Many untranslated WWAN strings (`msgstr ""`) likely fall back to English, causing mixed-language UX.
  - `fuzzy` strings may be semantically stale after upstream source changes.
  - Security/telephony prompts (PIN/PUK, remaining tries) are high-impact; poor translation can mislead users.
  - Search-term entries must preserve delimiter format; mistakes reduce panel search matching.
- **Study notes**:
  - Prioritize WWAN and SIM-lock entries first due to operational sensitivity.
  - Validate plural forms and `%` format placeholders exactly (`%u`, `%1$u`, `%d`).
  - Review `fuzzy` entries systematically, then clear fuzzy flags only after confirmation.
  - Treat `#~` block as historical reference, not active translation scope.
