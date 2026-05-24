# Research: sources/desktop/gtk/po/ru.po

Source group: `group-010695-2cd150ae6f46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ru.po`

**Purpose**
- Russian localization catalog for GTK/GDK/GSK/tooling runtime and UI text.
- Maps English `msgid` strings to Russian `msgstr`, including errors, dialogs, accessibility roles, print options, developer tools, and inspector UI.

**Important symbols / configuration**
- PO header metadata drives localization behavior:
  - `Language: ru`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=3; ...` (critical for Russian plural logic)
  - `POT-Creation-Date` / `PO-Revision-Date` for sync state.
- Core PO constructs used heavily:
  - `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"accessibility"`, `"printer option"`).
  - `msgid_plural` + `msgstr[0..2]` for pluralized strings.
  - `#, c-format` markers for runtime format placeholders.
  - Source references `#:` pointing to originating C/UI files.
- Special literal control strings that must stay structurally valid:
  - `calendar:week_start:1`, `calendar:MY`, `default:mm`, time/date format tokens like `%H:%M`, `%Y`.

**Dependencies**
- Depends on GTK upstream POT extraction from many modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`, `gtk/ui/*.ui`).
- Consumed by gettext tooling (`msgfmt`/runtime gettext lookup); correctness depends on placeholder and plural compatibility with source strings.

**Integration role**
- Serves as the Russian translation layer across:
  - Core runtime error reporting (GL/EGL/Vulkan, clipboard, DnD, image loaders).
  - End-user widgets/dialogs (file chooser, print dialog, color/font chooser, places sidebar).
  - Accessibility vocabulary and inspector/developer tooling.
- Directly impacts UX quality, troubleshooting clarity, and accessibility terminology consistency for RU locale users.

**Risks**
- **Format-string safety:** any mismatch in `%s/%d/%u/%p` ordering or count can break runtime messages.
- **Mnemonic/accelerator conflicts:** underscore-marked labels (`_Open`, `_Save`, etc.) can conflict or lose shortcuts if inconsistent.
- **Plural/context regressions:** Russian plural handling is complex; wrong `msgstr[n]` or missing `msgctxt` causes grammatical/UI errors.
- **Token-sensitive entries:** values like `calendar:MY`, `default:mm`, format specifiers must remain exact.
- **Quality drift / possible defects visible in excerpt:** e.g., `SRA4` translated as `SRA3` appears suspicious; some terminology is inconsistent or partially transliterated.

**Study notes**
- This file is broad and operationally critical: prioritize QA around `c-format`, plural entries, and accelerator-marked strings.
- Use `msgfmt --check` and focused UI smoke tests (file chooser, print, inspector, accessibility announcements) after updates.
- Review obsolete (`#~`) strings only for historical context; they do not affect active runtime unless reintroduced.

