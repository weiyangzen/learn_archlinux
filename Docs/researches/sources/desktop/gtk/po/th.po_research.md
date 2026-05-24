# Research: sources/desktop/gtk/po/th.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/th.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/th.po/chunk-fe51c3230f60-00001-of-00002_research.md` |
| 2 | 262144-329602 | `Docs/researches/chunks/sources/desktop/gtk/po/th.po/chunk-fe51c3230f60-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fe51c3230f60-00001-of-00002`

## CHUNK Notes — `sources/desktop/gtk/po/th.po` (bytes `0-262144`, chunk `1/2`)

### Purpose
Thai gettext catalog for GTK/GDK/GSK and related GTK tools. It maps English `msgid` strings to Thai `msgstr` for runtime UI/errors/help text localization.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+`
  - `POT-Creation-Date: 2025-10-17`
  - `PO-Revision-Date: 2025-10-23`
  - `Language: th`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Thai has one plural form in this catalog)
- Uses gettext conventions:
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `printer option`, etc.)
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%p`, `%lx` placeholders
  - plural entries via `msgid_plural` + `msgstr[0]`
- UI accelerator markers are preserved in translations via `_` (e.g. `_Open`, `_Cancel`) and must remain unique per dialog/menu scope.
- Contains locale behavior directives encoded as strings, e.g.:
  - `calendar:week_start:0`
  - `calendar:MY`
  - year/number format tokens (`%Y` → `%EY`, `%d`, time formats)

### Dependencies
- Consumed by gettext/libintl tooling (`msgfmt`, runtime locale loading).
- Source references span many GTK subsystems:
  - `gdk/*` (clipboard, drag/drop, GL/EGL/GLX/WGL/Vulkan, loaders)
  - `gtk/*` (dialogs, file chooser, accessibility, inspector, print)
  - `tools/*` CLI utilities (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, etc.)

### Integration role
- Acts as the Thai localization layer for both app-facing GTK widgets/dialogs and developer tooling diagnostics.
- High breadth: core desktop UX (file dialogs, printing, places sidebar), accessibility role names, graphics backend errors, and tool help/usage text.
- Context-rich translations ensure the same English token can be translated differently by feature domain.

### Risks
- Placeholder integrity risk: any mismatch in `%` specifiers/order can break formatting at runtime.
- Accelerator conflicts risk: duplicate `_` mnemonics in same UI scope can degrade keyboard navigation.
- Context drift risk: same `msgid` across contexts can be mistranslated if `msgctxt` handling is missed.
- Terminology consistency risk across very large domain coverage (graphics, print, accessibility, CLI).
- Chunk ends mid-file (`too`), so validation requires chunk 2 for full-catalog checks.

### Study notes
- Prioritize QA checks on:
  - all `c-format`/plural entries,
  - accelerator uniqueness in major dialogs,
  - calendar/number/time locale directives,
  - high-impact user flows (file chooser, print dialog, mount/network UI).
- This chunk shows broad and recently updated coverage; full confidence requires whole-file compile/lint (`msgfmt --check`) after including chunk 2.

### Chunk 2: `chunk-fe51c3230f60-00002-of-00002`

## CHUNK Notes: [sources/desktop/gtk/po/th.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/th.po) (bytes `262144-329602`)

### Purpose
This chunk is the tail portion of the Thai GTK translation catalog (`.po`). It maps English UI/CLI strings (`msgid`) to Thai (`msgstr`), especially for icon-cache tooling and a large archive of older/retired GTK strings.

### Important symbols and configuration
- `#: tools/updateiconcache.c:<line>` links messages to source call sites; current live strings here are mostly `updateiconcache` CLI/status/errors.
- `#, c-format` marks format-string messages with placeholders like `%s`, `%d`; translation must preserve placeholder structure/order safety.
- `msgctxt` disambiguates identical English text by context (for example action names, stock labels, media/navigation labels).
- `#, fuzzy` flags uncertain translations needing reviewer confirmation.
- `#~` marks obsolete/removed entries retained for translation history; most of this chunk is obsolete backlog.
- Multi-line `msgid/msgstr` blocks include option/help text (for example `--ignore-theme-index`) and newline-sensitive output.

### Dependencies
- GNU gettext PO tooling and GTK i18n build pipeline consume this file.
- Runtime integration depends on message IDs in GTK/GDK/tools source matching catalog keys exactly.
- `updateiconcache` option/help strings tie to command-line parser definitions in GTK tools sources.

### Integration role
- Provides Thai localization for user-facing diagnostics/help in GTK desktop stack components.
- Serves as both active translation source and historical memory (obsolete entries) for future translation reuse.
- Helps keep CLI UX and GUI terminology consistent across GTK modules via shared translated phrases and contexts.

### Risks
- `c-format` mismatch risk: placeholder count/order/type errors can break output or crash in strict format checking.
- Stale `#~` mass can hide what is truly active, increasing maintenance and review noise.
- `fuzzy` entries may ship low-confidence wording if not resolved.
- Context collisions: same English token with different `msgctxt` can be mistranslated if translators ignore context.
- Typography/encoding edge cases (Thai spacing, punctuation, smart quotes, newline preservation) can alter CLI readability.

### Study notes
- For active-impact review, prioritize non-`#~` entries first, especially `updateiconcache` messages in this chunk.
- Audit all `c-format` entries with automated `msgfmt --check-format`.
- Track `fuzzy` and unresolved strings as explicit QA debt.
- If curating this file, consider periodic pruning or separation strategy for obsolete entries to improve signal-to-noise.
