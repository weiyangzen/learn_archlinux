# Research: sources/desktop/gtk/po/el.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/el.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/el.po/chunk-40b0df1a8108-00001-of-00002_research.md` |
| 2 | 262144-343751 | `Docs/researches/chunks/sources/desktop/gtk/po/el.po/chunk-40b0df1a8108-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-40b0df1a8108-00001-of-00002`

## CHUNK Notes — `sources/desktop/gtk/po/el.po` (bytes 0–262144)

### Purpose
- Greek (`el`) gettext catalog for GTK/GDK/GSK UI text, errors, tool messages, accessibility labels, print dialogs, and inspector/tooling strings.
- Maps English `msgid` → Greek `msgstr`, including contextual variants via `msgctxt`.

### Important symbols/configuration
- PO header metadata is present and significant:
  - `Language: el`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-02-19`, `PO-Revision-Date: 2023-08-14` (catalog appears older than template)
- Uses gettext constructs heavily:
  - `msgid_plural` + `msgstr[0]/msgstr[1]`
  - `#, c-format` entries with `%s/%d/%u/%p/...`
  - `msgctxt` domains such as `keyboard label`, `accessibility`, `printer option`, `OpenType layout`.
- Contains `#, fuzzy` markers and some empty `msgstr ""` untranslated entries.
- Includes obsolete strings (`#~ ...`) near the end of this chunk.

### Dependencies
- GNU gettext pipeline (`xgettext/msgmerge/msgfmt`) and GTK i18n loading.
- Source references point across GTK subsystems (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`), indicating wide coupling to runtime UI and diagnostics.

### Integration role
- This file is the Greek localization source used to produce compiled MO catalogs consumed by GTK apps.
- Directly affects end-user UI text quality across desktop backends (X11/Wayland/Win32/macOS), printing, accessibility, inspector, and CLI tools.

### Risks observed in this chunk
- Translation freshness risk: POT date newer than PO revision date.
- Runtime-format risk: any mismatch in `c-format` placeholders can cause incorrect output or runtime warnings.
- Incomplete localization risk: fuzzy/empty entries will degrade UX consistency (fallback to English).
- Terminology consistency risk across technical domains (OpenGL/Vulkan, accessibility, typography/OpenType, printing).
- Chunk is partial and ends mid-obsolete section, so full-file completion status cannot be concluded from this view alone.

### Study notes
- Prioritize audit of:
  - `#, fuzzy` and empty `msgstr` entries.
  - All `c-format` strings for placeholder parity/order.
  - Pluralized entries for Greek grammar correctness under `n != 1`.
- For this catalog, key high-impact areas are error paths (clipboard, graphics backends, file chooser, printing) and accessibility role/action labels.

### Chunk 2: `chunk-40b0df1a8108-00002-of-00002`

## CHUNK: `sources/desktop/gtk/po/el.po` (bytes 262144–343751)

### Purpose
This chunk is part of the Greek gettext catalog for GTK, and is dominated by **obsolete entries** (`#~`) plus a few `fuzzy` markers. It preserves historical translations for UI strings, diagnostics, and format/plugin messages.

### Important symbols and localization mechanics
- `#~ msgid` / `#~ msgstr`: obsolete source/translation pairs (kept for history, not active).
- `msgctxt`: disambiguation contexts (`"Stock label"`, `"Action name"`, `"input method menu"`, `"paper size"`, etc.).
- `#, fuzzy`: translation flagged as uncertain/outdated.
- Placeholder-sensitive strings: `%s`, `%d`, `%ld`, `%u`, `%p`, plural forms (`msgid_plural` + indexed `msgstr[n]`).
- Mnemonic markers with underscores (`_Open`, `C_redits`) used for keyboard accelerators.

### Dependencies
- GNU gettext toolchain and PO parsing rules.
- GTK/GDK/GdkPixbuf string extraction and runtime i18n lookup.
- Correct printf-style formatting behavior in callers (format placeholders must match exactly).

### Integration role
- Acts as localization data backing GTK-related UX and error text in Greek.
- In this chunk specifically, many strings are legacy GTK stock actions, inspector/debug labels, file chooser text, printing options, and extensive image-loader error messages (BMP/GIF/PNG/TIFF/etc.).
- Because entries are mostly `#~`, this section likely serves as translation memory/reference more than active runtime catalog content.

### Risks
- **Placeholder drift risk** if obsolete strings are revived without revalidation.
- **Mnemonic collisions** in translated `_` accelerator keys.
- **Terminology inconsistency** across old UI paradigms (GTK stock items, legacy wording).
- **Fuzzy carryover** can reintroduce low-confidence translations.
- Technical strings (codec/format errors) are easy to mistranslate and can reduce troubleshooting clarity.

### Study notes
- Treat this chunk as historical context; check non-`#~` portions of `el.po` for active behavior.
- If reactivating entries, verify:
  1. placeholder parity,
  2. accelerator uniqueness per dialog/menu,
  3. current GTK terminology alignment,
  4. plural rule correctness for Greek.
