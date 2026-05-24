# Research: sources/desktop/xdg-desktop-portal-kde/po/el/xdg-desktop-portal-kde.po

Source group: `group-017688-5d463a4e7b0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/el/xdg-desktop-portal-kde.po`

**Purpose**
- Greek (`el`) localization catalog for `xdg-desktop-portal-kde`.
- Maps English UI/security/permission strings from C++/QML sources to Greek for portal dialogs (screen share, remote desktop, file chooser, shortcuts, USB, wallpaper, etc.).

**Important symbols / configuration**
- PO header metadata:
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2024-09-19`
  - `Language: el`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Uses contextual keys heavily (`msgctxt`) for disambiguation (`@title:window`, `@action:button`, tooltip/info contexts).
- Contains pluralized entries (`msgid_plural` with `msgstr[0/1]`).
- Contains `#, fuzzy` entries and empty `msgstr` entries (unfinished or potentially outdated translations).
- Contains obsolete historical entries prefixed with `#~`.

**Dependencies**
- Source string references tie directly to runtime code paths in `src/*.cpp` and `src/*.qml` (e.g., `screencast.cpp`, `remotedesktopdialog.cpp`, `ScreenChooserDialog.qml`).
- Relies on KDE i18n/gettext toolchain (`kde-format`, `kde-kuit-format`) and markup-aware translation handling (`<filename>`, `<application>`, `<shortcut>`, Markdown-like list bullets in some strings).

**Integration role**
- Loaded by KDE localization at runtime to render Greek UI text for portal permission prompts and status notifications.
- Critical in trust-sensitive flows (remote control, input capture, screen sharing availability/errors, privileged access prompts), where wording affects user consent decisions.

**Risks**
- Untranslated/fuzzy strings in security-critical dialogs can cause mixed-language UX and reduce clarity of permission scope.
- Markup-bearing messages (`kde-kuit-format`, embedded tags, Markdown bullets) are fragile: incorrect translation can break formatting or semantics.
- Old obsolete strings (`#~`) indicate churn; possible divergence from current UX terminology.
- Revision date (2024) is older than template date (2026), implying likely lag versus latest upstream strings.

**Study notes**
- Prioritize review of empty/fuzzy entries in:
  - `GlobalShortcutsDialog`, `InputCapture*`, `RemoteDesktop*`, `ScreenChooser*`, `WallpaperDialog`, USB access prompts.
- Validate plural handling and context-specific tone consistency for permission verbs (`Allow`, `Deny`, `Forbid`, `Approve`).
- Run i18n QA/lint (format specifier/markup checks) before release to catch tag/bullet/context breakage.


