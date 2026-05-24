# Research: sources/desktop/xdg-desktop-portal-kde/po/sv/xdg-desktop-portal-kde.po

Source group: `group-017727-1995d7b361d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/sv/xdg-desktop-portal-kde.po`

**Purpose**
- Swedish (`sv`) gettext catalog for `xdg-desktop-portal-kde`.
- Localizes user-facing portal dialogs/notifications (file chooser, app chooser, screencast, remote desktop, input capture, USB, wallpaper, user info, shortcuts, etc.) referenced from C++ and QML sources.

**Important symbols/configuration**
- PO header metadata is present and current for this branch:
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-01-22`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Uses standard gettext keys:
  - `msgid`/`msgstr` for source/translation
  - `msgctxt` for disambiguation (`@title:window`, `@info`, etc.)
  - plural entries with `msgid_plural` + `msgstr[0|1]`
- Contains `#, fuzzy` entries and many `#~` obsolete entries (historical/deleted strings).

**Dependencies**
- Depends on gettext tooling and KDE i18n pipeline (extraction from referenced `src/*.cpp` and `src/*.qml`).
- Runtime dependency is KDE/Qt localization loading for portal UI strings.

**Integration role**
- This file is the Swedish language layer for portal permission UX.
- Directly affects trust/safety prompts where clarity is critical (screen share, remote control, input capture, background activity).

**Risks**
- Some active entries are fuzzy or untranslated (`msgstr ""`), causing fallback to source language or lower-quality UX.
- Security-sensitive prompts must preserve exact intent; mistranslation can affect user consent decisions.
- Context-sensitive strings with placeholders (`%1`, `%2`) and markup (`<filename>`, `<application>`, Markdown bullet lines) are error-prone if formatting is altered.

**Study notes**
- Prioritize review of fuzzy/new strings in `inputcapture.cpp`, `InputCaptureDialog.qml`, and `PipeWireDelegate.qml`.
- Validate placeholder and markup integrity (`msgfmt --check` style validation).
- Check whether intentionally English `msgstr` entries in remote desktop privilege bullets are policy-driven or pending translation.

