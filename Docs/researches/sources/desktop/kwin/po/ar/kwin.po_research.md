# Research: sources/desktop/kwin/po/ar/kwin.po

Source group: `group-010949-a5f172631f72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ar/kwin.po`

**Purpose**
- Arabic (`Language: ar`) gettext catalog for KWin UI/CLI/runtime strings.
- Localizes user-visible text across compositor backends, debug tools, effects/plugins, window actions, Wayland/X11 session options, and error reporting.

**Important Symbols / Configuration**
- PO header metadata is active and recent:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-21`
  - `Plural-Forms: nplurals=6; ...` (Arabic plural logic)
  - `X-Generator: Lokalize 23.08.5`
- Uses `msgctxt` extensively to disambiguate identical source words by UI context (mouse button labels, actions, placeholders, etc.).
- Includes parameterized strings (`%1`, `%2`, `%3`) and KUIT/markup-bearing messages (`<para>`, `<application>`, `<emphasis>`), requiring placeholder/markup fidelity.
- Contains active and obsolete entries (`#~`) preserving historical translations after source removals/changes.

**Dependencies**
- Consumed by KDE i18n/gettext tooling (`kde-format`) during build/runtime locale loading.
- Coupled to source string extraction from many KWin modules (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugin `*.ui/*.qml/*.cpp`, `rulesettings.kcfg`).
- Relies on correct Qt/KDE argument substitution and plural selection behavior at runtime.

**Integration Role**
- This file is the Arabic language surface for a broad cross-section of KWin:
  - Core compositor/session messaging.
  - Input/debug diagnostics.
  - Effect/plugin configuration UIs.
  - Window management actions and shortcuts.
  - Output management and capture/screencast/screenshot UX.
- Acts as a compatibility layer between rapidly changing upstream source strings and Arabic end-user UX continuity.

**Risks**
- High churn area: many modules and plugin strings in one catalog increase fuzzy/outdated translation risk after upstream updates.
- Placeholder and markup integrity risk (`%n`, HTML-like KUIT tags) can break runtime formatting if altered incorrectly.
- Terminology consistency risk across similar concepts (e.g., “compositor”, “output”, “desktop”, “tile”, “switcher”) due distributed contributions.
- Obsolete (`#~`) entries can obscure review signal if not periodically pruned/validated against current POT.

**Study Notes**
- For research/debugging localization issues, prioritize context-aware checks:
  - Verify `msgctxt`-sensitive duplicates first.
  - Validate pluralized entries with Arabic 6-form cases.
  - Spot-check strings with `%` placeholders and KUIT tags.
- Mapping source references (`path:line`) is valuable for tracing user-reported wording problems back to exact KWin subsystem.
- Given breadth, targeted QA by feature cluster (debug console, Wayland startup flags, window actions, specific plugins) is more effective than full-file linear review.

