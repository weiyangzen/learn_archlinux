# Research: sources/desktop/xdg-desktop-portal-kde/po/it/xdg-desktop-portal-kde.po

Source group: `group-017704-773874b42387`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/it/xdg-desktop-portal-kde.po`

**Purpose**
- Italian (`Language: it`) gettext catalog for `xdg-desktop-portal-kde`.
- Provides localized UI/security prompts for portal features (app chooser, file picker, screencast, remote desktop, input capture, USB, wallpaper, shortcuts, user info, etc.).

**Important symbols and configuration**
- Standard PO header metadata:
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-15`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 26.04.0`
- Uses `msgctxt` heavily to disambiguate identical strings by UI role (`@title:window`, `@action:button`, tooltip/info contexts).
- Contains KDE formatting markers:
  - `#, kde-format`
  - `#, kde-kuit-format`
  - Inline XML-like tags (`<filename>`, `<application>`, `<interface>`, `<shortcut>`, `<command>`, `<nl/>`, `<emphasis>`), which must be preserved.
- Source mappings (`#: src/...`) tie each message to C++/QML callsites.

**Dependencies**
- GNU gettext PO tooling and KDE localization workflow.
- Runtime string extraction/lookup from C++ and QML code paths in `src/`.
- Correct handling of KUIT/markup-aware rendering in KDE UI components.

**Integration role**
- Acts as the Italian localization layer for permission/security-critical portal dialogs.
- Affects user trust/comprehension for sensitive actions (screen sharing, remote control, background execution, device access).
- Includes active entries and historical obsolete entries (`#~`) used as translation history/reference, not runtime strings.

**Risks**
- Placeholder/markup integrity risk: `%1`, `%2`, plural forms, and XML-like tags must remain structurally correct.
- Context sensitivity risk: same surface string in different `msgctxt` can require different translation.
- Semantic drift risk in security prompts can alter perceived permission scope.
- Obsolete (`#~`) entries may confuse maintenance if reused accidentally without checking current source semantics.

**Study notes**
- Prioritize QA on high-impact permission text blocks (`remotedesktop*`, `screencast*`, `inputcapture*`, `screenchooserdialog*`).
- Validate pluralized strings and app-name substitutions in both unknown-app and named-app branches.
- Run `msgfmt --check` (or equivalent CI check) to catch format/tag/plural errors early.


