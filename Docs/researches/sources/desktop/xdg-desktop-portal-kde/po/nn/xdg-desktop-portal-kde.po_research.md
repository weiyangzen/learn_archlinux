# Research: sources/desktop/xdg-desktop-portal-kde/po/nn/xdg-desktop-portal-kde.po

Source group: `group-017713-650a322c8320`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/nn/xdg-desktop-portal-kde.po`

**Purpose**
- Norwegian Nynorsk (`Language: nn`) localization catalog for `xdg-desktop-portal-kde`.
- Provides translated UI text for permission/security dialogs, file/app choosers, screencast/remote-desktop flows, USB access, wallpaper setting, and input capture prompts.

**Important symbols/configuration**
- Standard gettext PO header metadata is present, including:
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2025-03-23`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.12.3`
- Uses `msgctxt` heavily to disambiguate identical strings by UI role (window titles, button labels, tooltips, unknown-app variants).
- Format flags matter:
  - `kde-format` and `kde-kuit-format` indicate KDE/KUIT markup handling (`<application>`, `<filename>`, `<command>`, `<shortcut>`, Markdown-list snippets, etc.).
- Contains `msgid_plural` entries requiring two Nynorsk forms.

**Dependencies**
- Gettext tooling (`msgid`/`msgstr`, plural handling, fuzzy workflow).
- KDE i18n + KUIT rendering rules (markup must be preserved).
- Bound to source callsites in C++/QML (`src/*.cpp`, `src/*.qml`) shown by location comments.

**Integration role**
- Runtime localization layer for user-facing consent and privacy/security decisions in portal flows.
- Directly affects clarity of high-trust prompts (allow/deny, background execution, screen sharing, remote control, shortcut registration).
- Missing or fuzzy translations likely fall back to English while rest of UI stays localized.

**Risks**
- Many entries are `#, fuzzy` or have empty `msgstr`, including sensitive prompts (global shortcuts, USB access, remote control privilege wording, wallpaper access, screen sharing availability).
- Security-impacting phrasing can become ambiguous if fuzzy text is accepted without review.
- Markup-sensitive strings (`kde-kuit-format` and embedded Markdown list markers) risk breakage if translators alter structural tokens.
- Terminology consistency risk across similar permission verbs: “Allow/Approve/Share/Forbid/Deny”.

**Study notes**
- Prioritize review of untranslated/fuzzy strings in permission-critical dialogs first (remote desktop, screen cast, input capture, USB, global shortcuts).
- Validate plural/unknown-app variants as paired sets to avoid mixed-language UX.
- Cross-check strings with markup placeholders (`%1`, `%2`, XML-like tags) for placeholder/order integrity.
- Useful follow-up audit metrics: fuzzy count, empty `msgstr` count, and completion status by feature area (shortcuts, screencast, remotedesktop, wallpaper, userinfo).

