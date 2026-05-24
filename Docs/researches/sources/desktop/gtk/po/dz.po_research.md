# Research: sources/desktop/gtk/po/dz.po

Source group: `group-010645-c82e8f2dcea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/dz.po`

**Purpose**
- Dzongkha (`Language: dz`) GNU gettext catalog for GTK/GDK UI and runtime messages.
- Localizes core toolkit surfaces: file chooser, print dialogs/backends, input methods, keyboard labels, icon/theme errors, parser/serialization errors, mount/auth dialogs, and stock UI labels.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: gtk+.HEAD.dz`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2006-08-09` (very old vs template date)
  - `Content-Type: text/plain; charset=utf-8`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Uses gettext context heavily (`msgctxt`) for disambiguation:
  - `"keyboard label"`, `"Accelerator"`, `"print operation status"`, `"paper size"`, etc.
- Contains translator workflow markers:
  - many `#, fuzzy` entries (needs review)
  - many empty `msgstr ""` (untranslated)
  - large `#~` obsolete block (historical/removed strings).

**Dependencies**
- Depends on gettext PO toolchain and GTK i18n loading for locale `dz`.
- References source keys from many GTK/GDK modules via `#:` comments; correctness depends on matching `msgid` + `msgctxt` from those C sources.
- Formatting safety depends on printf-style placeholder parity (`%s`, `%d`, `%u`, `%H:%M`, `%d %%`, plural entries).

**Integration role**
- Runtime language pack component for GTK-based apps when Dzongkha locale is active.
- Impacts usability in high-frequency flows (open/save, search, print, authentication, error dialogs) and accessibility labels/tooltips.

**Risks**
- **Staleness risk:** revision date predates many strings; likely partial coverage.
- **Quality risk:** numerous `fuzzy` mappings may be semantically wrong; several untranslated strings remain in English.
- **Formatting risk:** placeholder/mnemonic mistakes can cause broken UI text or runtime format issues.
- **Control-token risk:** special tokens must stay exact (`default:mm`, `default:LTR`, `calendar:MY`, `calendar:week_start:0`); mistranslation breaks behavior.
- **Context risk:** same English terms appear across contexts; wrong context translation can mislabel controls.
- **Obsolete clutter:** large `#~` section may hide current gaps during maintenance.

**Study notes**
- Prioritize audit of:
  - empty/fuzzy entries in file chooser, print/auth, and error/status paths.
  - pluralized entries and `%` format strings for strict parity.
  - context-sensitive labels (`keyboard label`, stock labels, print option labels).
- Validate with gettext tooling (`msgfmt --check --check-format`) and compare against current POT to quantify drift.
- Separate active vs obsolete maintenance focus: ignore `#~` for runtime coverage, but mine it for candidate translations to recover missing strings.

