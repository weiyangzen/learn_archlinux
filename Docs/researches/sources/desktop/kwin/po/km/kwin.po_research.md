# Research: sources/desktop/kwin/po/km/kwin.po

Source group: `group-011065-5096ae270e8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/km/kwin.po`

**Purpose**
- Khmer (`km`) gettext catalog for KWin UI/runtime strings.
- Maps English `msgid` to Khmer `msgstr` for core window manager, Wayland/X11 backends, debug console, effects/plugins, dialogs, shortcuts, rules, and error messages.

**Important symbols / configuration**
- Header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2012-06-14` (very old vs template date)
  - `Language: km`
  - `Plural-Forms: nplurals=1; plural=0;`
- Localization structure:
  - `msgctxt` used heavily to disambiguate identical words in different UI contexts.
  - `#, kde-format` indicates KDE i18n formatting semantics.
  - Placeholder-bearing strings (`%1`, etc.) require strict positional preservation.
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` entries are obsolete historical translations retained for reference.

**Dependencies**
- KDE translation pipeline (`ki18n`/`kde-format`) and gettext PO tooling.
- Upstream source extraction from many KWin modules (`main_wayland.cpp`, `debug_console.cpp`, plugins, QML, `.ui`, `.kcfg`).
- Runtime depends on locale selection and compiled translation artifacts (`.mo`/KDE equivalent deployment).

**Integration role**
- Provides user-facing Khmer text across:
  - Core WM actions (move/resize/fullscreen/tiling/desktops/screens).
  - Diagnostics and error paths (ICC profile, PipeWire/screencast, output management, Xwayland crash).
  - Config UIs (`.ui`, QML, KCM options) and shortcut/action labels.
- Acts as cross-cutting UX layer for nearly every KWin subsystem.

**Risks**
- Large untranslated surface: many `msgstr ""` entries imply fallback to English.
- Staleness risk: 2012 revision date with 2026 template suggests drift in terminology and missing new features.
- `fuzzy` entries can ship incorrect or semantically outdated translations.
- Placeholder/format risks (`%1`, HTML/KUIT markup) if modified incorrectly can break rendering or meaning.
- Security/permission prompts (e.g., remote control/input capture) need precise translation; ambiguity can cause unsafe user decisions.

**Study notes**
- This file is a good index of KWin feature breadth by source reference alone.
- High-priority review clusters:
  1. Safety-critical dialogs (`helpers/killer`, EIS remote-control prompts).
  2. Error/diagnostic messages (output management, screencast, ICC profiles).
  3. Action/shortcut labels where consistency matters (`useractions.cpp`, `tabbox`, `virtualdesktops`).
- QA focus should include placeholder integrity, context correctness (`msgctxt`), and fuzzy cleanup before completeness work.

