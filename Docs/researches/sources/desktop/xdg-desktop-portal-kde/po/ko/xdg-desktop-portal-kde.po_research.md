# Research: sources/desktop/xdg-desktop-portal-kde/po/ko/xdg-desktop-portal-kde.po

Source group: `group-017707-6262e5ad94a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/xdg-desktop-portal-kde/po/ko/xdg-desktop-portal-kde.po`

- **Purpose**: Korean (`ko`) localization catalog for `xdg-desktop-portal-kde`, covering user-facing portal dialogs for app chooser, file picker, screen sharing/casting, remote desktop, input capture, USB access, wallpaper, shortcuts, and related permission prompts.
- **Important symbols/config**:
  - PO header metadata: `POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2026-04-26`, translator/team fields, `X-Generator: Lokalize 25.08.1`.
  - Plural rule: `Plural-Forms: nplurals=1; plural=0;` (correct for Korean).
  - Context-heavy keys via `msgctxt` (e.g., `@title:window`, `@info`, `@action:button`) are critical to disambiguate identical English strings.
  - Source mapping comments (`#: src/...`) tie strings to C++/QML callsites.
  - Contains active `#, fuzzy` entries and many obsolete `#~` historical entries.
- **Dependencies**:
  - GNU gettext PO tooling (`msgid/msgstr/msgctxt`, fuzzy workflow).
  - KDE i18n stack (`kde-format`, `kde-kuit-format`) and runtime consumers in referenced `src/*.cpp` and `src/*.qml`.
  - Upstream template synchronization with `.pot` updates.
- **Integration role**:
  - Supplies localized text for security-sensitive consent flows (screen/input/device/user-info permissions), so wording directly affects user trust and consent clarity.
  - Falls back to source language when translations are missing.
- **Risks/quality flags**:
  - `src/inputcapture.cpp:225` has empty `msgstr` for `"%1 will be able to manage input in the future."` (likely English fallback at runtime).
  - Several `fuzzy` translations may be stale or semantically outdated after source-string changes.
  - Permission/security prompts are high-risk if mistranslated (could invert meaning of allow/deny consequences).
  - Minor context typo in source context string (`@title:nofication`) appears in catalog; may hinder translator clarity.
- **Study notes**:
  - Prioritize review of all permission-related strings (`Allow`, `Forbid`, remote control/input capture/screen sharing prompts).
  - Resolve `fuzzy` entries and the empty `msgstr` first.
  - Validate catalog with gettext checks (format placeholders, KUIT tags like `<application>`, `<shortcut>`, `<filename>`).
  - Obsolete `#~` entries are useful history but not runtime-active; can be ignored for behavior analysis.

