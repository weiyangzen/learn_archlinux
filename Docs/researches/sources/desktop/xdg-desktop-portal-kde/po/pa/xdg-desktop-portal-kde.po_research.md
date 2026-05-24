# Research: sources/desktop/xdg-desktop-portal-kde/po/pa/xdg-desktop-portal-kde.po

Source group: `group-017714-ff587efd7ef7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/xdg-desktop-portal-kde/po/pa/xdg-desktop-portal-kde.po](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal-kde/po/pa/xdg-desktop-portal-kde.po)

- **Purpose**
  - Punjabi (`pa`) localization catalog for `xdg-desktop-portal-kde` UI/permission flows.
  - Maps English `msgid` strings (from C++/QML sources) to Punjabi `msgstr` for runtime dialogs and notifications.

- **Important symbols / configuration**
  - Header metadata drives translation behavior:
    - `POT-Creation-Date: 2026-05-14`
    - `PO-Revision-Date: 2025-02-28`
    - `Plural-Forms: nplurals=2; plural=n != 1;`
    - `X-Generator: Lokalize 24.12.2`
  - Uses `msgctxt` heavily to disambiguate identical strings across UI locations (`@title:window`, `@action:button`, tooltip contexts, etc.).
  - Includes pluralized entries via `msgid_plural` + `msgstr[0/1]`.
  - Contains active entries, fuzzy entries (`#, fuzzy`), and obsolete historical entries (`#~`).

- **Dependencies**
  - Standard GNU gettext `.po` pipeline (`msgid/msgstr/msgctxt`, plural rules).
  - KDE i18n formatting markers (`kde-format`, `kde-kuit-format`) and inline KUIT tags (`<filename>`, `<command>`, `<application>`, `<shortcut>`, `<nl/>`, `<emphasis>`), which translators must preserve.
  - Coupled to string keys extracted from source files referenced by comments (e.g., `src/screencast.cpp`, `src/ScreenChooserDialog.qml`, etc.).

- **Integration role**
  - Localization layer for many portal features: app chooser, file picker, global shortcuts, input capture, screen cast/share, remote desktop, USB access, user info sharing, wallpaper setting.
  - Source references indicate this file is a cross-cutting translation surface for permission/security UX across the portal stack.

- **Risks**
  - Multiple empty `msgstr` entries indicate untranslated strings; user-facing Punjabi may fall back to source language.
  - `fuzzy` entries may be outdated after source-string changes, increasing semantic drift risk.
  - Sensitive permission text (remote control/input/screen share) requires exact meaning; mistranslation can affect user consent clarity.
  - KUIT/placeholder integrity risk: malformed or altered `%1/%2` and markup tags can break formatting or meaning.
  - Header date mismatch (`POT` newer than `PO revision`) suggests pending sync work.

- **Study notes**
  - Prioritize review of untranslated/fuzzy strings in high-risk permission dialogs (`RemoteDesktop*`, `ScreenChooser*`, `InputCapture*`, `GlobalShortcuts*`, `UsbDialog*`, `WallpaperDialog*`).
  - Verify placeholder and markup parity between `msgid` and `msgstr`.
  - Obsolete `#~` entries are useful for evolution history but should not be treated as active UI text.

