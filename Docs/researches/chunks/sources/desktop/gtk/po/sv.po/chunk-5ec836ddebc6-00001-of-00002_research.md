### `sources/desktop/gtk/po/sv.po` (chunk 1/2) — Research Notes

**Purpose**
- Swedish localization catalog for GTK (`Language: sv`) covering runtime UI, accessibility labels, error messages, dialogs, print stack, inspector, and CLI tooling text.
- Maps English source strings (`msgid`) to Swedish translations (`msgstr`) for user-facing output across GTK/GDK/GSK and tools.

**Important symbols/configuration**
- Gettext PO metadata is present and current to early 2026:
  - `Project-Id-Version: gtk`
  - `POT-Creation-Date: 2026-02-25`
  - `PO-Revision-Date: 2026-02-27`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses core PO constructs extensively:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `printer option`).
  - `msgid_plural`/`msgstr[0..1]` for plural handling.
  - `#, c-format` and printf placeholders (`%s`, `%d`, `%u`, `%p`, etc.).
  - Obsolete entries marked with `#~` retained as history.
- Contains translator instructions that are behavior-sensitive (calendar week start, date/time formats, protocol literals like `ftp://`, `%d` vs `%Id`, etc.).

**Dependencies**
- Depends on gettext toolchain semantics (PO parsing, plural rules, format checks).
- Coupled to source references (`#:`) in GTK/GDK/GSK code and `.ui` files; translation usage spans:
  - platform backends (`x11`, `wayland`, `win32`, `macos`, `android`)
  - rendering stacks (OpenGL/EGL/GLX/Vulkan)
  - file chooser, places sidebar, printing backends (CUPS/CPDB/file/win32)
  - inspector and command-line tools (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, etc.).

**Integration role**
- Serves as a central i18n layer enabling Swedish UX consistency across both GUI widgets and diagnostic/tool output.
- Critical for accessibility and keyboard/accelerator usability via context-specific labels and action descriptions.
- Impacts platform-specific error clarity (clipboard, DnD, GL/Vulkan init, print/auth flows).

**Risks / quality concerns**
- High placeholder-risk surface: any mismatch in `c-format` strings can cause runtime formatting failures.
- Accelerator/menu mnemonic collisions possible due to `_` markers and translated wording.
- Context-sensitive strings (same English word in different `msgctxt`) can regress if edited without context awareness.
- Locale-behavior strings (calendar tokens, time/date formats, protocol examples) are easy to mistranslate and can break UX logic.
- Obsolete `#~` entries are large; risk of confusion during maintenance if stale wording is copied back inadvertently.

**Study notes**
- Treat this as a partial view (chunk 1/2); final conclusions should be confirmed against chunk 2 for completeness.
- Prioritize validation passes with format/plural checks when updating:
  - focus on `#, c-format`, plural entries, and translator-comment-constrained strings.
- If auditing quality, sample-check high-impact domains first: file chooser flows, printing/auth dialogs, accessibility role/action names, and GL/Vulkan/backend error paths.
