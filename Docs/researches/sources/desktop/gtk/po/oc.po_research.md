# Research: sources/desktop/gtk/po/oc.po

Source group: `group-010689-525ce5018f80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/oc.po`

- **Purpose**
  - Occitan (`oc`) gettext catalog for GTK UI/runtime strings.
  - Localizes user-facing text across GDK, GSK, GTK widgets, accessibility roles/actions, printing dialogs, inspector tools, and CLI tool messages.

- **Important symbols/configuration**
  - PO header defines project and locale metadata:
    - `Project-Id-Version: gtk+ HEAD`
    - `Language: oc`
    - `Plural-Forms: nplurals=2; plural=(n > 1);`
    - `POT-Creation-Date` / `PO-Revision-Date` indicate sync point with upstream template.
  - Uses gettext constructs:
    - `msgid` / `msgstr`
    - `msgctxt` for disambiguation (e.g., keyboard/accessibility/printing contexts)
    - `msgid_plural` + indexed `msgstr[n]`
    - Flags like `#, fuzzy` indicating uncertain/outdated translations.
  - Source references (`#:`) map each string back to C/UI files for traceability.

- **Dependencies**
  - GNU gettext PO toolchain (`msgfmt`, `msgmerge`, etc.) and GTK i18n build integration.
  - Runtime locale loading via GTK/Glib translation domain.
  - Indirect dependency on upstream source string stability (changes in `msgid` invalidate matches).

- **Integration role**
  - Acts as the Occitan locale layer for GTK runtime and tooling.
  - Provides translated strings for:
    - Core platform errors (clipboard, GL/EGL/Vulkan, DnD, image loaders).
    - Standard dialogs (file chooser, print, about, mount/auth prompts).
    - Accessibility semantics and inspector UI.
    - Command-line utilities (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, etc.).
  - If translations are missing/fuzzy, GTK typically falls back to source language (usually English).

- **Risks**
  - High count of empty `msgstr ""` entries -> untranslated UI fragments.
  - Numerous `fuzzy` entries may ship stale or semantically wrong wording.
  - Technical strings (GL/Vulkan/EGL, encoding, printing options) are error-prone to mistranslate.
  - Inconsistent terminology/style across very broad domains (a11y, graphics, CLI, print) can reduce UX coherence.

- **Study notes**
  - Prioritize cleanup by severity:
    1. Runtime error messages and auth/security prompts.
    2. Accessibility role/action strings.
    3. File chooser / print workflow strings.
  - Review all `#, fuzzy` entries first; then fill empty `msgstr`.
  - Validate pluralized and context-sensitive strings (`msgctxt`, `msgid_plural`) with `msgfmt --check`.
  - Because this file is large and cross-module, keep a glossary for recurring terms (Open/Save, Mount/Unmount, renderer/backend, etc.) to maintain consistency.

