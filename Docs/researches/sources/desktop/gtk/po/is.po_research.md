# Research: sources/desktop/gtk/po/is.po

Source group: `group-010667-81426fba60e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/is.po`

**Purpose**
- Icelandic (`Language: is`) gettext catalog for GTK/GDK/GSK/GTK tools UI and runtime messages.
- Maps English source strings (`msgid`) to Icelandic translations (`msgstr`) across core UI, accessibility, file chooser, printing, inspector, rendering/tooling errors, and platform backends.

**Important symbols / configuration**
- PO header fields define catalog behavior and provenance:
  - `Project-Id-Version: gtk+.master.is`
  - `POT-Creation-Date: 2024-11-11`
  - `PO-Revision-Date: 2024-11-15`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 23.08.5`
- Uses gettext constructs heavily:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `print operation status`).
  - `msgid_plural` + indexed `msgstr[0/1]` for plural handling.
  - Format-marked entries (`#, c-format`) with `%s`, `%d`, `%u`, etc.
- Contains lifecycle markers:
  - Active translations, some empty `msgstr ""` (untranslated).
  - Historical/obsolete entries prefixed `#~`.
  - Prior-source hints `#|` for updated strings.

**Dependencies**
- Gettext toolchain (`xgettext/msgfmt/msgmerge`) and GTK i18n loading.
- Tied to source references (`#: path:line`) from GTK modules; updated when upstream strings change.
- Runtime dependency on locale selection and installed MO files for `is` language.

**Integration role**
- Provides Icelandic text shown at runtime for GTK apps and GTK tools.
- Acts as a compatibility layer between rapidly changing upstream GTK strings and localized UX.
- Influences accessibility output quality (AT roles/actions), developer tooling messages, and end-user dialogs.

**Risks**
- Empty translations can cause fallback to English and mixed-language UI.
- Placeholder mismatch risk in `c-format` strings (ordering/types must remain exact).
- Context-sensitive ambiguity risk if `msgctxt` translations are inconsistent.
- Large surface area increases drift risk when upstream adds/changes strings.
- Obsolete entries can hide regression history but also add maintenance noise.

**Study notes**
- Prioritize auditing untranslated `msgstr ""` and recently changed `#|` entries first.
- Validate with `msgfmt --check-format` to catch format-specifier issues.
- Spot-check critical flows: file chooser, print dialogs, accessibility role/action labels, and backend error messages.
- Keep an eye on terminology consistency (e.g., “OpenGL/Vulkan”, file/clipboard/printing verbs) across contexts.

