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
