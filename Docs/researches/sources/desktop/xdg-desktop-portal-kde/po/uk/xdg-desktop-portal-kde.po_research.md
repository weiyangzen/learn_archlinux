# Research: sources/desktop/xdg-desktop-portal-kde/po/uk/xdg-desktop-portal-kde.po

Source group: `group-017730-e877b34c107b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/uk/xdg-desktop-portal-kde.po`

**Purpose**
- Ukrainian localization catalog for `xdg-desktop-portal-kde` UI strings (permission prompts, dialogs, notifications, labels).
- Maps English `msgid` entries from C++/QML sources to Ukrainian `msgstr`, including contextual variants (`msgctxt`) and plurals.

**Important symbols/configuration**
- Header metadata defines translation scope and tooling:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: uk`
  - `X-Generator: Lokalize 23.04.3`
- Plural logic is explicit and critical:
  - `Plural-Forms: nplurals=4; ...`
- KDE/i18n formatting markers are heavily used:
  - `#, kde-format`, `#, kde-kuit-format`
  - inline semantic tags like `<filename>`, `<application>`, `<command>`, `<shortcut>`, `<emphasis>`.
- Source references (`#: src/...`) tie each string to concrete portal components (app chooser, screencast, remote desktop, screenshot, USB, input capture, wallpaper, etc.).
- `#~` entries are obsolete/removed translations retained for history.

**Dependencies**
- GNU gettext PO tooling and runtime catalog loading.
- KDE translation pipeline (Lokalize, KDE formatting conventions, KUIT markup expectations).
- Upstream message extraction from C++/QML in `xdg-desktop-portal-kde`.

**Integration role**
- Provides all end-user Ukrainian text for security-sensitive portal consent flows (screen sharing, remote control, device access, background activity).
- Ensures grammatically correct singular/plural behavior in dynamic prompts (counts, app names, stream counts).
- Supports consistent wording across mixed C++ dialogs and QML UI.

**Risks**
- Any mismatch in placeholders/tags (`%1`, `%2`, XML-like tags) can break rendering or produce misleading prompts.
- Plural-form errors would cause incorrect grammar in permission dialogs.
- Translation nuance risk in consent/security text (Allow/Forbid/Approve/Deny) can affect user decisions.
- Obsolete `#~` strings may cause confusion during maintenance if reintroduced incorrectly.

**Study notes**
- This file is high-impact for trust and security UX, not just cosmetic i18n.
- Priority review targets: permission verbs, warning language, and all strings with rich markup/placeholders.
- Useful cross-check method: validate against referenced source files to confirm semantics and variable ordering stay aligned.

