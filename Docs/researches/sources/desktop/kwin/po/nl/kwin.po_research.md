# Research: sources/desktop/kwin/po/nl/kwin.po

Source group: `group-011091-97b418c5a858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nl/kwin.po`

- **Purpose**
  - Dutch (`Language: nl`) gettext catalog for KWin user-facing text: runtime notifications, action names, CLI/help strings, plugin/KCM UI labels, and error messages.
  - Includes both active translations and obsolete history entries (`#~`) from older KWin strings.

- **Important symbols / configuration**
  - PO header metadata is current and useful for sync tracking:
    - `POT-Creation-Date: 2026-05-22`
    - `PO-Revision-Date: 2026-05-20`
    - `X-Generator: Lokalize 26.04.1`
    - `Plural-Forms: nplurals=2; plural=n != 1;`
  - Core gettext fields used heavily:
    - `msgid` / `msgstr`
    - `msgctxt` for disambiguation (e.g., mouse buttons, action labels, KRunner keywords).
  - Source references (`#: path:line`) map each string to KWin C++/QML/UI/KConfig definition points.
  - Placeholder-bearing strings (`%1`, `%2`, `%3`) and markup-bearing strings (KUIT/HTML-like tags in dialogs) are prominent and correctness-critical.

- **Dependencies**
  - Depends on KWin source string extraction output (`.pot`) and KDE localization workflow (gettext + Lokalize).
  - Runtime dependency is KDE/Qt i18n loading (translated strings consumed across C++, `.ui`, and QML modules).
  - Coupled to many subsystems: Wayland/X11 backends, debug console, screencast/screenshot, rules engine, effects/plugins, user actions, virtual desktops.

- **Integration role**
  - Acts as the Dutch localization layer for a very wide KWin surface area, including:
    - Session/window management actions.
    - Input/debug diagnostics.
    - Security/permission prompts (remote input control).
    - Display/output management errors.
    - Plugin configuration pages and accessibility/UX messaging.
  - Ensures consistency of terminology across KWin core, helper utilities, and plugin UIs.

- **Risks**
  - Placeholder or markup mismatch risk (`%n`, `%1`, XML-like tags, accelerator `&` markers) can cause runtime formatting/UI issues.
  - High churn areas (Wayland options, output management, plugin actions) can drift if PO updates lag POT changes.
  - Obsolete block (`#~`) is useful history but can hide terminology drift and increase maintenance noise.
  - Context-sensitive strings (same English word in different contexts) rely on `msgctxt`; wrong context translation can regress UX clarity.

- **Study notes**
  - Prioritize review of strings tied to:
    - security prompts (`eis`),
    - command-line/options (`main_wayland.cpp`),
    - configuration/rules semantics (`rulesettings.kcfg`),
    - error paths (ICC, PipeWire, output management).
  - For QA, validate with gettext checks (`msgfmt --check`) and compare against latest POT to catch placeholder/context regressions quickly.


