# Research: sources/desktop/kwin/po/fa/kwin.po

Source group: `group-011008-aec0b702da61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/fa/kwin.po`

- **Purpose:** Persian (`fa`) gettext catalog for KWin UI/UX strings (window manager core, Wayland/X11 backends, effects, debug console, helpers, plugins, rules, and actions). It localizes runtime UI text and command/help strings for Persian users.

- **Important symbols/configuration:**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2026-05-22`, but very old `PO-Revision-Date: 2007-07-31`.
  - Locale behavior: `Language: fa`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - Context and format controls: `msgctxt`, `#, kde-format`, `#, kde-kuit-format`, `#, fuzzy`.
  - Placeholder-bearing strings (`%1`, `%2`, etc.), plus XML-like KUIT markup (`<para>`, `<application>`, `<emphasis>`), which must remain structurally valid.
  - Contains many obsolete entries prefixed with `#~` (historical/deleted upstream strings).

- **Dependencies:**
  - GNU gettext PO toolchain (`msgfmt`, merge/update tooling).
  - KDE i18n stack (KI18n/KLocalizedString semantics, context-sensitive lookups).
  - Upstream KWin source locations referenced by `#:` comments for traceability.

- **Integration role:**
  - Acts as the Persian localization layer consumed at runtime when KWin resolves translatable IDs.
  - Reflects broad cross-module integration: compositor, input/debugging, Wayland management, effects config UIs, user actions, and plugin QML/UI forms.

- **Risks / quality concerns visible in this file:**
  - Large untranslated surface (`msgstr ""` for many modern strings).
  - Numerous `fuzzy` translations and some clearly context-misaligned carryovers (e.g., directional/button labels mapped from unrelated older strings).
  - Header staleness vs. new POT date suggests catalog drift and likely low functional coverage for current KWin.
  - High risk of placeholder/markup breakage if edits are not format-checked.

- **Study notes / next checks:**
  - Prioritize untranslated and fuzzy entries in high-frequency UI paths (window menu/actions, overview/tabbox, error dialogs).
  - Validate with format checks (`msgfmt --check-format`) and context review for `msgctxt`-sensitive terms.
  - Reconcile terminology consistency (window/screen/desktop/action verbs) and update translator metadata once refreshed.

