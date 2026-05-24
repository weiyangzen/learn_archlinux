# Research: sources/desktop/gnome-control-center/po/be@latin.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/be@latin.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/be@latin.po/chunk-7ee65deb14a0-00001-of-00002_research.md` |
| 2 | 262144-330488 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/be@latin.po/chunk-7ee65deb14a0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7ee65deb14a0-00001-of-00002`

## CHUNK Notes: `sources/desktop/gnome-control-center/po/be@latin.po` (bytes 0–262144)

### Purpose
This file is a GNU gettext PO catalog for **Belarusian (Latin script)** translations of GNOME Control Center UI text.  
This chunk contains the header plus a large cross-panel set of localized strings (Apps, Display, Network, Privacy, Power, Printers, System, Users, etc.).

### Important Symbols / Configuration
- `msgid` / `msgstr`: source English string -> localized translation.
- Header metadata:
  - `Project-Id-Version: gnome-control-center main`
  - `Language: be@latin`
  - `POT-Creation-Date: 2025-03-20`
  - `PO-Revision-Date: 2025-03-21`
  - `Plural-Forms: nplurals=3; ...`
- Pluralized entries use `msgid_plural` + `msgstr[0..2]` (critical for Slavic grammar).
- Contextual disambiguation via `msgctxt` (e.g., display rotation, profile quality, battery labels).
- Format-sensitive entries:
  - `#, c-format` placeholders (`%s`, `%d`, `%u`, `%1$s`…) must stay structurally compatible.
- UI semantics embedded in strings:
  - Mnemonics (`_Cancel`, `_Apply` etc.),
  - GTK markup (`<b>`, `<a href=...>`),
  - Escapes/newlines (`\n`), punctuation, and units.

### Dependencies
- Tied directly to GNOME Control Center source paths noted in references (`#: panels/...`, `shell/...`, `.ui`, `.c`).
- Runtime dependency on gettext/locale loading; translated strings are consumed by GTK/libadwaita UI and C code.
- Depends on stable source msgids from upstream template (`.pot`) and consistent plural-rule handling.

### Integration Role
- Provides end-user localization layer for the **entire settings app**.
- High-coverage file: many core flows (permissions, networking, security, remote desktop, fingerprint, printing, power, region/time) are represented, so translation quality directly affects usability and trust.

### Risks
- Placeholder/mnemonic/markup mismatches can cause broken UI, missing accelerators, or runtime formatting issues.
- Terminology drift across panels can confuse users (same concept translated differently).
- In this chunk, there are a few review candidates:
  - `msgid "Secure network (WPA)"` translated as `(WEP)` appears inconsistent.
  - Minor punctuation/typo artifacts (e.g., duplicated period in one calibration string).
  - Translator uncertainty markers (`# ?`) near some rotation terms suggest unresolved wording.

### Study Notes
- For validation, prioritize automated checks (`msgfmt --check`) and targeted review of:
  - `c-format` entries,
  - mnemonic collisions (`_`),
  - plural entries,
  - markup-bearing strings.
- Because this is **chunk 1 of 2**, final quality assessment should wait until the second chunk is reviewed for consistency across the full file.

### Chunk 2: `chunk-7ee65deb14a0-00002-of-00002`

## File: `sources/desktop/gnome-control-center/po/be@latin.po` (chunk `00002/00002`)

### Purpose
Belarusian (Latin script) gettext catalog for GNOME Control Center and bundled components.  
This chunk localizes user-facing strings for `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `gvc` audio controls.

### Important symbols/configuration
- `msgid` / `msgstr`: source-to-translation mappings.
- `msgctxt`: disambiguates identical English strings by UI context (for example password mode, cursor size, network mode).
- Plural handling via `msgid_plural` + `msgstr[0..2]` (3-form plural language behavior).
- `#, c-format`: translations must preserve printf placeholders and ordering (`%s`, `%d`, `%u`, `%ld`, `%1$u`, `%-d %B`).
- Translator directives in comments are operationally important:
  - “Do NOT translate/localize semicolons” in `.desktop` search keywords.
  - Accessibility/date formatting notes.
- High coupling to GNOME UI resource files (`*.ui`, `*.desktop.in`, `*.policy.in`, `*.gschema.xml`, C sources).

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt`) and locale runtime loading.
- GNOME Control Center panel modules and schemas referenced in `#:` comments.
- GLib/GTK formatting and plural-resolution behavior at runtime.

### Integration role
- Compiled into locale binaries (`.mo`) and loaded when locale `be@latin` is active.
- Provides all panel labels, toggles, errors, hints, and accessibility text in Settings.
- Supports search discoverability via localized `.desktop` keyword lists.

### Risks
- **Format-string mismatch risk** in `c-format` entries (placeholder type/order drift can crash or misrender).
- **Plural-form correctness risk** if indices don’t align with catalog header plural rule (header not shown in this chunk).
- **Keyword parsing risk** if semicolon structure in search terms is altered.
- **Potential string defect in chunk**:  
  `Failed to load session history file ‘%s’: %s` has translated form `‘%s: %s` (appears to miss closing quote around `%s`), worth validation against upstream/source intent.
- Similar English strings with different contexts (`Unknown error` vs `Unknown Error`) must remain context-safe.

### Study notes
- Treat this as a **partial view**; check header metadata (`Plural-Forms`, charset, language team) in chunk 1.
- Run `msgfmt --check --check-format` on the full PO before merge.
- Spot-check high-risk sections: SIM/PIN/PUK flows, password-policy hints, screen-time chart accessibility descriptions, and `.desktop` keyword tails (`...;` ending).
