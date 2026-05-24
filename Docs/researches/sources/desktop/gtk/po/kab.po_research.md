# Research: sources/desktop/gtk/po/kab.po

Source group: `group-010669-cde36e3af9e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/kab.po`

- **Purpose**
  - Kabyle (`kab`) gettext catalog for GTK/GDK/GSK and GTK tools.
  - Maps English `msgid` strings to Kabyle `msgstr` for runtime UI, error, accessibility, printing, inspector, and CLI tool text.

- **Important symbols / configuration**
  - Header metadata is critical: `Project-Id-Version: gtk main`, `Language: kab`, `Content-Type: UTF-8`.
  - Plural rule is explicitly set: `Plural-Forms: nplurals=2; plural=n>1;`.
  - Uses `msgctxt` heavily (e.g., `keyboard label`, `accessibility`, `printing option`) to disambiguate identical source strings.
  - Contains `c-format` and pluralized entries (`msgid_plural`), requiring strict placeholder and plural-index correctness.
  - Workflow metadata (`X-DL-*`, `X-Generator`) indicates GNOME localization pipeline + translator tooling.

- **Dependencies**
  - GNU gettext toolchain (`.po` -> `.mo`) and GTK i18n loading at runtime.
  - Tied to upstream source references (`#: gdk/...`, `gtk/...`, `tools/...`) and template updates from GTK POT generation.
  - Depends on locale behavior for date/time/number formatting choices embedded in translatable control strings.

- **Integration role**
  - Central localization surface for most GTK-visible strings, including:
    - Backend/runtime errors (OpenGL/Vulkan/EGL, clipboard/DnD, image loaders).
    - Core widgets/dialogs (file chooser, print dialogs, about dialog, shortcuts, inspector).
    - Accessibility role/action vocabulary and keyboard labels.
    - Developer tools (`gtk-builder-tool`, `gtk-image-tool`, `gtk-path-tool`, `gtk-rendernode-tool`, etc.).

- **Risks**
  - Large number of empty `msgstr` entries means fallback to English and inconsistent UX.
  - High risk around format strings (`%s`, `%d`, `%u`, `%p`, `%%`), markup (`<a href=...>`), and accelerator markers (`_`) if altered incorrectly.
  - Context-sensitive short labels (keyboard/modifier names, print option labels) can break UI clarity if overly long/inconsistent.
  - Pluralization or translator-instruction violations (e.g., protocol tokens, calendar control values) can cause functional text issues, not just wording issues.

- **Study notes**
  - Prioritize untranslated high-frequency flows: file chooser, print pipeline, network/storage dialogs, inspector.
  - Run validation-focused checks (`msgfmt --check` style) for format placeholders, plural forms, and escaped markup.
  - Audit consistency for technical vocabulary across domains (accessibility, color/typography/OpenType, printer statuses).
  - Keep an eye on “special control” strings (`calendar:*`, `%d/%Id`, protocol examples) since these affect behavior/format expectations.

