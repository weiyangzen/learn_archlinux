# Research: sources/desktop/gtk/po/zh_CN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/zh_CN.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/zh_CN.po/chunk-03ba05f56ee6-00001-of-00002_research.md` |
| 2 | 262144-270596 | `Docs/researches/chunks/sources/desktop/gtk/po/zh_CN.po/chunk-03ba05f56ee6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-03ba05f56ee6-00001-of-00002`

## CHUNK Notes — `sources/desktop/gtk/po/zh_CN.po` (bytes 0–262144)

### Purpose
- Simplified Chinese (`zh_CN`) gettext catalog for GTK/GDK/GSK and GTK tools UI/diagnostics.
- Maps English `msgid` to Chinese `msgstr` across runtime errors, widgets, accessibility text, print dialogs, inspector UI, and CLI tool messages.

### Important symbols/configuration seen
- PO header metadata:
  - `Project-Id-Version: gtk master`
  - `POT-Creation-Date: 2026-03-06`
  - `PO-Revision-Date: 2026-03-07`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Extensive `msgctxt` use to disambiguate identical source strings (e.g., `keyboard label`, `accessibility`, `printer option`, `OpenType layout`, `paper size`).
- Location references (`#:`) point to many modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`) for traceability.
- Contains active entries plus large obsolete block (`#~`) at end, indicating historical churn.

### Dependencies
- Depends on gettext PO/MO toolchain semantics (contexts, plural handling, format placeholders).
- Tightly coupled to GTK source message keys and placeholder formats (`%s`, `%d`, `%u`, positional `%1$s/%2$s` etc.).
- Locale behavior assumptions appear in date/time/number formatting strings and calendar keys (`calendar:week_start:*`, `calendar:MY/YM`).

### Integration role
- This is a cross-cutting localization asset: one file feeds Chinese text across core rendering backends, file chooser, printing stack, inspector, and command-line utilities.
- Translation correctness here directly affects UX clarity, supportability (error messages), and accessibility narration in Chinese.

### Risks observed in this chunk
- **Terminology/context mismatches** are present in some entries, e.g.:
  - `WGL version ...` translated as `EGL ...` (backend acronym mismatch).
  - `No applications found for ... files` translated with “选择找到...” (semantic error).
  - `Stacker %d` translated as `贴纸 %d` (likely wrong domain term).
  - `Services` in Quartz UI translated as `设备` (likely context mismatch).
- **High placeholder risk** due to many formatted strings; any `%`/positional mismatch can break runtime formatting.
- **Inconsistency risk** from mixed translation styles (technical terms transliterated vs localized) across very large scope.
- **Maintenance risk** from large obsolete tail (`#~`): increases noise and can hide regressions during review.
- Chunk ends mid-obsolete entry, so full-file validation still needed after reading chunk 2.

### Study notes
- Prioritize QA on:
  - backend-specific diagnostics (`EGL/GLX/WGL/Vulkan`) and printing terminology.
  - entries with positional placeholders and plural handling.
  - context-heavy UI labels (`msgctxt`) where wrong domain meaning is easy.
- For repo-wide research, this file is a high-impact localization hub; translation regressions here propagate to many GTK surfaces.

### Chunk 2: `chunk-03ba05f56ee6-00002-of-00002`

## `sources/desktop/gtk/po/zh_CN.po` (chunk `262144-270596`)

### Purpose
This chunk is a **Simplified Chinese gettext PO segment** for GTK desktop UI text, mostly covering printing, file chooser, workspace/window actions, and app-launch dialogs.

### Important Symbols / Configuration
- `#~` prefix: marks **obsolete/deprecated translation entries** (kept for history, normally ignored at build/runtime by `msgfmt`).
- `msgid` / `msgstr`: source string to translated string mapping.
- `msgctxt`: context disambiguation (e.g., `"paper size"`, `"volume percentage"`, `"progress bar label"`).
- Format placeholders and escapes:
- `%s`, `%d`, `%%` must stay structurally consistent between `msgid`/`msgstr`.
- Multiline strings (`"\n"`), quoted punctuation, and locale-specific typography are present.
- Mnemonic markers like `(_L)`, `(_C)`, etc. indicate keyboard accelerators and must remain unique per UI scope.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, PO/POT workflow).
- GTK/GNOME i18n loading (locale resolution to `zh_CN` catalog).
- Runtime modules inferred from strings: print backend/status, file chooser/bookmarks/places, workspace/window manager actions, app association chooser.

### Integration Role
- Acts as locale data consumed by GTK-based components.
- Because entries here are obsolete (`#~`), this chunk is mainly **translation memory/reference**, not active UI text unless reintroduced upstream.

### Risks
- Placeholder drift risk if obsolete entries are copied back without format validation.
- Terminology inconsistency across old/new strings (e.g., “位置/地点/文件夹” style choices).
- Accelerator conflicts (`(_X)`) if old translations are restored without checking sibling labels.
- Potential punctuation/spacing inconsistencies in mixed Chinese-English technical strings.

### Study Notes
- Verify active translations elsewhere in the same file (non-`#~` entries) before drawing product-language conclusions.
- Run format validation on active catalog: `msgfmt --check-format --check-header`.
- If reusing old strings, compare against current POT to avoid reviving removed UX wording.
