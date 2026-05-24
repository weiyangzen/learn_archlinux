# Research: sources/desktop/kwin/po/sr@ijekavian/kwin.po

Source group: `group-011170-24b4d3411ee8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sr@ijekavian/kwin.po`

- **Purpose**
  - Serbian Ijekavian (`sr@ijekavian`) localization catalog for KWin UI/CLI/runtime messages.
  - Maps English source strings (`msgid`) to translated strings (`msgstr`) across core compositor, debug tools, helpers, effects/plugins, and window actions.

- **Important symbols/configuration**
  - PO metadata shows a **new template date** (`POT-Creation-Date: 2026-05-22`) but **old translation revision** (`PO-Revision-Date: 2017-12-03`), indicating drift.
  - Locale/plural config is explicit: `Plural-Forms: nplurals=4; ...` (critical for `%n` plural correctness in Serbian).
  - KDE-specific metadata present: `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`, `kde-format` flags, `msgctxt` disambiguation.
  - Source references (`#: path:line`) span many KWin components (`debug_console.cpp`, `main_wayland.cpp`, `useractions.cpp`, plugin QML/UI, etc.).

- **Dependencies**
  - Standard gettext PO toolchain semantics (`msgid/msgstr`, fuzzy/obsolete handling).
  - KDE i18n formatting behavior (context-aware strings, placeholders like `%1`, and KUIT markup in some messages).
  - Runtime consumers are KWin binaries/plugins that request localized strings by key/context.

- **Integration role**
  - Acts as the locale pack input used when KWin renders menus, dialogs, notifications, action names, and plugin settings in Serbian.
  - Includes both C++ and QML/UI-origin strings, so it bridges multiple UI surfaces consistently.

- **Risks**
  - High untranslated volume (`msgstr ""` on many newer strings) can cause mixed-language UX.
  - `fuzzy` entries may be semantically stale after source text changes.
  - Placeholder/markup safety risk: `%1`, `%2`, KUIT tags, and accelerator markers must remain structurally valid.
  - Terminology consistency risk across modules (e.g., “Window”, “Desktop”, “Screen”, gesture/tablet terms).
  - Large obsolete block (`#~`) can hide historical intent but also add maintenance noise.

- **Study notes**
  - Prioritize review of newer domains with many empties: Wayland startup/options, debug console tablet/gesture labels, screencast/pipewire errors, overview/grid/tile UI, and output management validation errors.
  - Validate pluralized entries and shortcut/action labels first, since they are user-visible and interaction-critical.
  - Check consistency between related action pairs (toggle on/off, move/switch, load/unload, allow/deny) to avoid contradictory UI wording.

