# Research: sources/desktop/kwin/po/he/kwin.po

Source group: `group-011025-62e5595b987a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/kwin/po/he/kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/he/kwin.po)

**Purpose**
Hebrew (`Language: he`) gettext catalog for KWin. It localizes user-visible strings across compositor core, Wayland/X11 backends, debug console, helpers, plugins, rules UI, and window actions.

**Important symbols/configuration**
- Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `X-Generator`.
- Plural handling is explicitly configured via `Plural-Forms` with 4 plural categories (critical for `%1 second(s)` style entries).
- `msgctxt` is heavily used to disambiguate identical English strings by UI context (buttons, actions, placeholders, technical labels).
- Source references (`#:`) map each string to C++/QML/UI/KCFG origins, useful for traceability.
- KDE formatting markers appear throughout: `kde-format`, `kde-kuit-format`; strings include placeholders (`%1`, `%2`, `%3`), accelerator markers (`&`), and ellipsis usage.

**Dependencies**
- Gettext PO workflow and KDE i18n tooling (KI18n extraction/lookup conventions implied by markers and contexts).
- Translation editing tooling (header shows `Lokalize`).
- Upstream KWin source modules that emit these msgids (`*.cpp`, `*.ui`, `*.qml`, `*.kcfg`).

**Integration role**
Acts as a runtime localization layer for Hebrew sessions: KWin loads these translations to render menus, dialogs, shortcuts, diagnostics, and plugin configuration text consistently in Hebrew across desktop/window-management paths.

**Risks**
- Placeholder/format mismatch risk (`%1` etc.) can break runtime text or produce malformed UI.
- Accelerator collisions (`&`) in translated menu actions may create duplicate shortcuts.
- Context-sensitive terms can drift (same English token translated differently in separate `msgctxt`s).
- RTL + technical token mixing (`X11`, `Wayland`, `Qt::Key`, `V120`) can reduce readability if punctuation/order is off.
- Visible possible data issue in snippet: `"Extra Button 8"` translated same as button 7 (`"כפתור נוסף 7"`), suggesting at least one numbering inconsistency.
- Obsolete entries (`#~`) indicate churn; stale terminology can leak if not pruned carefully.

**Study notes**
- Good high-signal clusters for behavior mapping: `debug_console.cpp`, `useractions.cpp`, `main_wayland.cpp`, `rulesettings.kcfg`, and plugin config UIs.
- This file is broad enough to infer KWin feature surface (input, compositing, screencast, virtual desktops, tiling, accessibility-related actions) without reading code first.
- Header dates near `2026-05` suggest actively maintained localization, so diffs over time are meaningful for feature-change tracking.

