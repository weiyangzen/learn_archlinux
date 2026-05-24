# Research: sources/desktop/kwin/po/ne/kwin.po

Source group: `group-011089-cc19e4687ec3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ne/kwin.po`

**Purpose**
- Nepali (`ne`) localization catalog for KWin UI/runtime strings.
- Maps English `msgid` values to Nepali `msgstr` for window manager core, Wayland/X11 backends, debug console, plugins, KCM UIs, rule settings, and window actions.

**Important symbols/configuration**
- Header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2007-11-01` (very old vs template date)
  - `Language: ne`
  - `Plural-Forms: nplurals=2; plural=n !=1`
- Uses contextual disambiguation heavily via `msgctxt` (critical for overloaded words like “Left”, “Right”, “Close”, etc.).
- Contains `#, fuzzy` entries (needs translator review).
- Large amount of untranslated entries (`msgstr ""`).
- Contains obsolete historical entries marked `#~` (kept for reference, not active translations).

**Dependencies**
- gettext PO format toolchain and KDE i18n extraction/merge workflow.
- String sources referenced across many KWin C++/QML/UI files (`debug_console.cpp`, `main_wayland.cpp`, plugin `*.ui/*.qml`, `rulesettings.kcfg`, etc.).
- Runtime localization depends on exact key matching of `msgid` + `msgctxt`.

**Integration role**
- Single language pack artifact bridging many KWin subsystems:
  - Core compositor/runtime errors
  - Input/debug event labels
  - Command/action names and shortcut labels
  - Effect/plugin configuration UIs
  - Wayland/X11/session/output-management diagnostics
- Also acts as a signal of upstream feature growth: many newer Wayland/plugin strings exist but are untranslated in Nepali.

**Risks**
- Staleness risk: 2007 revision vs 2026 template means major coverage gaps.
- UX quality risk from fuzzy or semantically wrong carryovers (e.g., directional terms translated from older unrelated strings).
- Context-sensitive terms may be mistranslated if `msgctxt` is ignored by translators/tools.
- Operational risk: diagnostics and permission/security prompts (e.g., remote input control, termination dialogs) staying untranslated can reduce clarity for Nepali users.

**Study notes**
- Prioritize review by domains: safety-critical prompts, system errors, and frequently used window actions first.
- Validate fuzzy entries with context references (`file:line` hints are present).
- Keep terminology consistent across window-management actions (move/resize/maximize/tile/desktops/screens).
- Treat `#~` entries as historical only; focus updates on active untranslated/fuzzy entries.

