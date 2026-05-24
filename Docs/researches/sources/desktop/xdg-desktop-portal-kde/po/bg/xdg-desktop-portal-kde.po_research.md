# Research: sources/desktop/xdg-desktop-portal-kde/po/bg/xdg-desktop-portal-kde.po

Source group: `group-017682-124e47a6650a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/bg/xdg-desktop-portal-kde.po`

**Purpose**
- Bulgarian (`Language: bg`) localization catalog for `xdg-desktop-portal-kde`.
- Supplies translated UI/security prompts for portal features: app chooser, file picker, screen share/cast, remote desktop/control, input capture, global shortcuts, USB access, wallpaper, user info.

**Important symbols/configuration**
- Standard gettext PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata.
- Plural rule: `Plural-Forms: nplurals=2; plural=n != 1;` (Bulgarian plural handling).
- Rich-text/context markers heavily used:
  - `msgctxt` for semantic disambiguation (`@title:window`, `@action:button`, etc.).
  - `kde-format` / `kde-kuit-format` for KDE formatting tags (`<filename>`, `<application>`, `<shortcut>`, `<nl/>`, markdown list bullets).
- Contains active, fuzzy, and obsolete entries:
  - `#, fuzzy` on some input-capture strings.
  - One current entry with empty translation: `msgid "%1 will be able to manage input in the future."` has `msgstr ""`.
  - `#~` obsolete historical strings retained for reference.

**Dependencies**
- Gettext PO toolchain and KDE localization workflow (Lokalize metadata present).
- Runtime string keys originate from C++/QML sources referenced in comments (`src/*.cpp`, `src/*.qml`).

**Integration role**
- Directly affects user-facing consent/security UX in KDE portal dialogs.
- Critical for permission clarity (remote control, input capture, screen sharing) in sandbox/app mediation flows.

**Risks**
- Fuzzy/empty translations can cause fallback to source language or inconsistent Bulgarian UX.
- Security-sensitive phrasing quality matters; mistranslations can mislead consent decisions.
- Mixed terminology consistency risk across similar permission prompts (e.g., remote/input control phrases).
- Obsolete entries can distract maintenance if not periodically pruned/reconciled with POT updates.

**Study notes**
- Prioritize review of all `fuzzy` and empty `msgstr` entries.
- Validate terminology consistency for permission verbs (Allow/Approve/Deny/Forbid) and device/input-control wording.
- Re-check placeholders and markup preservation (`%1`, `%2`, XML-like tags, markdown bullets) to avoid runtime formatting issues.

