# Research: sources/desktop/kwin/po/sa/kwin.po

Source group: `group-011148-3a91e4ddbaa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/sa/kwin.po`

- **Purpose**
  - Sanskrit (`Language: sa`) GNU gettext PO catalog for KWin UI/CLI/runtime strings.
  - Localizes messages from many KWin subsystems (Wayland/X11 backends, debug console, effects/plugins, rules, session/window actions, dialogs).

- **Important symbols/configuration**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2025-03-02`, translator/team fields.
  - Plural config: `Plural-Forms: nplurals=2; plural=(n>2);`.
  - Core PO units used heavily: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), `#, fuzzy`, and obsolete entries (`#~`).
  - Placeholder-bearing and formatted strings are common (`%1`, `%2`, `%3`, KUIT/XML-like markup such as `<application>`, `<para>`, `<emphasis>`), requiring strict placeholder/tag preservation.

- **Dependencies**
  - KDE i18n/gettext toolchain (`kde-format` markers, Lokalize generator metadata).
  - Upstream KWin source extraction from C++/QML/UI/KCFG files (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugin UIs, rules settings).

- **Integration role**
  - Acts as the Sanskrit localization layer consumed by KWin at runtime and by KCM/effect configuration UIs.
  - Cross-cuts nearly all user-facing surfaces: interactive prompts, action names, settings labels, error paths, and diagnostics.

- **Risks / quality flags seen in this file**
  - Multiple `fuzzy` entries indicate uncertain/outdated translations.
  - Some entries remain untranslated (`msgstr ""`) for newer strings (e.g., several “Hold …”, “Group/Mode/Is Mode Switch”, some output-management/workspace labels).
  - Terminology consistency risk (mixed transliteration/English tokens like `right control`, `OpenGL`, `Qt::Key`, `V120`).
  - Potential semantic mismatches in a few strings (some translations appear approximate or copied from older wording).
  - High breakage risk if placeholders/markup are altered in translated text.

- **Study notes**
  - Prioritize review of all `fuzzy` and empty `msgstr` entries against the newest POT.
  - Validate placeholder and KUIT tag integrity with automated checks.
  - Do consistency pass for repeated technical terms (“pointer/input/window/menu/control key”).
  - Recheck plural handling coverage in entries with singular/plural forms.


