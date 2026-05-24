# Research: sources/desktop/kwin/po/zh_TW/kwin.po

Source group: `group-011227-5f08dac3f08e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/zh_TW/kwin.po`

### Purpose
Traditional Chinese (`zh_TW`) localization catalog for KWin UI/CLI/runtime messages.  
It maps English source strings (`msgid`) to translated strings (`msgstr`) across core compositor code, helpers, plugins, QML/UI forms, and window-rule metadata.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-21`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese single plural form)
  - `X-Generator: Lokalize`
- Localization mechanics:
  - `msgctxt` is heavily used to disambiguate identical strings in different UI meanings.
  - Source references (`#: path:line`) tie each entry to exact C++/QML/UI/KCFG locations.
  - Obsolete history retained via `#~` entries; includes legacy/deprecated wording.
  - Some entries marked `#, fuzzy` indicate uncertain translation needing review.

### Dependencies
- GNU gettext PO toolchain semantics (`msgid/msgstr/msgctxt`, obsolete/fuzzy flags).
- KDE i18n pipeline (KI18n extraction/merge, Lokalize workflows).
- Upstream KWin source churn: message keys depend on strings in C++, QML, `.ui`, `.kcfg`.

### Integration Role
- Ships as language resource consumed by KWin at runtime when locale is `zh_TW`.
- Affects:
  - User-facing menus/actions, dialogs, error messages, plugin settings, shortcut names.
  - Developer/support UX strings (debug console, support info, crash/kill dialogs).
  - Configuration schema labels (window rules, compositor/plugin options).
- Serves as compatibility bridge by keeping removed/old strings in obsolete blocks for translator history.

### Risks
- Semantic drift risk when upstream msgids change but translations lag.
- Technical-term consistency risk (e.g., input events, gestures, graphics terms, Wayland/X11 vocabulary).
- Potential mistranslations in event labels can mislead debugging workflows.
- Fuzzy/obsolete entries can mask unresolved updates if not triaged before release.
- Formatting/token risks:
  - Placeholder integrity (`%1`, `%2`) must remain exact.
  - KUIT/XML markup (`<para>`, `<application>`) must stay structurally valid.

### Study Notes
- This file is a high-signal index of KWin surface area: by scanning references, you can map major subsystems (Wayland backend, debug console, screencast, effects, rules engine, user actions).
- Review focus for future passes:
  - Event/action opposites (press/release, enable/disable) for correctness.
  - Consistent terminology for “output/screen/desktop/window”.
  - Remove or resolve `fuzzy` entries and validate old `#~` messages no longer needed.

