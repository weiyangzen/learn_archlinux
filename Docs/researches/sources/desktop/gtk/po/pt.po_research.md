# Research: sources/desktop/gtk/po/pt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/pt.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/pt.po/chunk-a34aabc0ff7c-00001-of-00002_research.md` |
| 2 | 262144-265012 | `Docs/researches/chunks/sources/desktop/gtk/po/pt.po/chunk-a34aabc0ff7c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a34aabc0ff7c-00001-of-00002`

## `sources/desktop/gtk/po/pt.po` (chunk 1/2)

### Purpose
Portuguese (`pt`) gettext catalog for GTK/GDK/GSK and bundled GTK tools. It localizes runtime errors, widget labels, accessibility role/action names, print dialogs, inspector UI, and CLI help/output.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: gtk`
  - `POT-Creation-Date: 2026-03-02`
  - `PO-Revision-Date: 2026-03-03`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO constructs heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `print option`, etc.)
  - `msgid_plural` + `msgstr[0..1]`
  - `#, c-format` for `%s/%d/%u/%p/%lx` placeholders
- Source references `#:` map each string back to GTK source files (good traceability for audits).
- Large translated enumerations are present:
  - keyboard key labels
  - accessibility roles
  - color names
  - OpenType feature names
  - paper-size names
  - printing option labels/values

### Dependencies
- GNU gettext toolchain and format semantics.
- GTK/GDK/GSK source string extraction/update pipeline.
- GNOME l10n workflow (header points to GNOME team and issue tracker).
- Runtime locale loading by GLib/GTK message catalogs.

### Integration role
This file is the Portuguese UI/error-text surface for a wide cross-section of GTK:
- platform backends (`x11`, `wayland`, `win32`, `macos`, `android`)
- rendering paths (OpenGL/EGL/GLX/Vulkan)
- file chooser, places sidebar, print stack, dialogs
- accessibility and inspector/dev tooling
- command-line helper tools under `tools/`

### Risks
- Placeholder correctness risk in `c-format` strings (order, count, and type).
- Pluralization correctness risk in `msgid_plural` entries.
- Context-sensitive collisions if `msgctxt` semantics are ignored during edits.
- Accelerator/shortcut marker risk (`_` mnemonics) causing duplicates/conflicts in UI.
- Literal-token translation risk (protocols, format tokens, CLI flags, `%` patterns).
- Terminology consistency drift (pt-PT style vs mixed variants) across massive catalogs.
- This chunk ends mid-file; avoid interpreting completeness/state from chunk 1 alone.

### Study notes
- High-impact audit zones in this chunk:
  - backend/graphics error paths (debuggability-critical)
  - file chooser + print dialogs (high user exposure)
  - accessibility role/action strings (assistive-tech quality)
  - inspector/tooling messages (developer UX)
- Preserve translator comments that constrain formatting and non-translatable tokens.
- Obsolete entries (`#~`) are included; they are historical and should not be treated as active runtime strings.

### Chunk 2: `chunk-a34aabc0ff7c-00002-of-00002`

## CHUNK Notes — `sources/desktop/gtk/po/pt.po` (bytes 262144–265012)

### Purpose
This chunk is a **Portuguese localization catalog segment** for GTK, and it appears to be mostly (or entirely) **obsolete entries** marked with `#~` (gettext “previous/removed” messages). It preserves historical translations rather than active runtime strings.

### Important Symbols / Configuration
- `#~ msgid` / `#~ msgstr`: Obsolete source/translation pairs retained in `.po`.
- `#~ msgctxt`: Context-qualified obsolete entries (e.g., `"input method menu"`).
- Strings include UI labels and diagnostics such as:
  - Rendering/debug options (`"Show Pixel Cache"`, `"Show Widget Resizes"`, `"Texture Rectangle Extension"`).
  - Printing/status text (`"printer offline"`, `"processing job"`, `"Print to Test Printer"`).
  - Input method names (`"Amharic (EZ+)"`, `"IPA"`, `"Multipress"`).
  - Protocol naming (`"Secure File Transfer Protocol"`).

### Dependencies
- Standard GNU gettext PO tooling and GTK i18n build flow.
- Runtime consumers are GTK components using translated string catalogs; however `#~` entries are typically not compiled into active `.mo` output unless manually restored.

### Integration Role
- Acts as **translation history/backlog** for Portuguese (`pt`) in GTK’s localization source tree.
- Useful for translators when reintroducing or reconciling removed/reworded UI text.
- Not a logic/config source file; no executable behavior defined here.

### Risks
- Obsolete translations can become stale or linguistically inconsistent if reactivated without review.
- Mixed terminology quality is visible in some entries (possible awkward phrasing), which may propagate if copied back into active messages.
- Context typo appears in an obsolete key: `"input menthod menu"` (likely historical source typo), which can hinder exact matching/reuse.

### Study Notes
- If auditing active localization quality, distinguish active entries from `#~` first.
- Track whether equivalent **non-obsolete** `msgid`s exist elsewhere in `pt.po` before reusing these translations.
- For modernization passes, review technical terms (printing, input methods, protocol naming) for current GTK glossary consistency.
