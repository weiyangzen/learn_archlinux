# Research: sources/desktop/kwin/po/tr/kwin.po

Source group: `group-011195-68d26d24df9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [`sources/desktop/kwin/po/tr/kwin.po`](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/tr/kwin.po)

**Purpose**
- Turkish (`Language: tr`) gettext catalog for KWin UI/CLI/runtime strings.
- Localizes user-facing text across compositor core, debug tools, plugins, rules UI, and error paths.
- Includes active and obsolete (`#~`) translations, so it also preserves historical string evolution.

**Important symbols/configuration**
- PO header metadata is important for tooling/state: `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `X-Generator`, `Plural-Forms`.
- `Plural-Forms: nplurals=2; plural=(n > 1);` controls plural branch selection for Turkish entries with `msgid_plural`.
- `msgctxt` disambiguates identical English strings used in different contexts (buttons, actions, labels, KRunner keywords, etc.).
- Source references (`#:`) map each string to concrete KWin files/lines, enabling traceability during updates.
- Keyboard accelerators and UI tokens appear in strings (`&`, `%1`, ellipsis, KUIT tags like `<application>`), and must be preserved exactly.

**Dependencies**
- Depends on GNU gettext PO workflow and KDE i18n stack (`kde-format`, KUIT handling, runtime locale loading).
- Coupled to KWin source string extraction (`.pot`) across C++, QML, and `.ui` files.
- Implicitly depends on translator tooling (here: Lokalize) and KDE l10n review practices.

**Integration role**
- Runtime localization layer for KWin on Turkish locales: notifications, action names, debug console labels, config dialogs, window operations, command descriptions.
- Covers broad feature surface: Wayland/X11 backends, ICC/color management errors, screencast/screenshot flows, effects/plugins, virtual desktops, tabbox, output management, rules (`*.kcfg`) UI.
- Helps preserve consistent terminology across core WM UX and plugin UIs.

**Risks**
- Placeholder/tag integrity risk: broken `%1`, KUIT/XML-like tags, or accelerators can cause malformed UI or incorrect behavior.
- Terminology consistency risk across many modules/plugins (same concept translated differently).
- Upstream churn risk: rapid KWin string changes can leave fuzzy/stale/missing translations.
- Quality anomalies exist in snapshot (example: `Extra Button 21` translated as `Ek Düğme 1`), indicating potential typo/regression.
- Obsolete block (`#~`) can confuse audits if not separated from active coverage.

**Study notes**
- This file is a high-signal index of KWin capabilities and failure modes, even without reading code.
- For research, use source refs to pivot into implementation hotspots: `debug_console.cpp`, `useractions.cpp`, `main_wayland.cpp`, output management, screencast/pipewire, rules settings.
- When validating localization quality, prioritize: placeholder safety, context-sensitive strings, shortcut markers, and plural entries.

