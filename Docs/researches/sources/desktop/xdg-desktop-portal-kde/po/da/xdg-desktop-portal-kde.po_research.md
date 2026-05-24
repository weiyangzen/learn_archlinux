# Research: sources/desktop/xdg-desktop-portal-kde/po/da/xdg-desktop-portal-kde.po

Source group: `group-017686-3eb5196fafcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/da/xdg-desktop-portal-kde.po`

**Purpose**
- Danish (`Language: da`) gettext catalog for `xdg-desktop-portal-kde` UI strings.
- Localizes user-facing prompts for sensitive portal flows: screen sharing/casting, remote desktop/control, input capture, app chooser, global shortcuts, USB access, wallpaper changes, file picker, screenshot, background activity.

**Important Symbols / Configuration**
- Standard PO header metadata is present: project/version fields, translator/team, charset, plural rules.
- `Plural-Forms: nplurals=2; plural=n != 1;` defines Danish plural handling.
- `POT-Creation-Date: 2026-05-14` vs `PO-Revision-Date: 2024-07-18` indicates template is newer than this translation.
- Extensive `msgctxt` usage (`@title:window`, `@info`, `@action:button`, etc.) disambiguates identical English strings by UI role.
- Multiple entries are marked `#, fuzzy` and multiple `msgstr` are empty, especially around newer features (global shortcuts, remote desktop wording, virtual output/share modes, wallpaper/user info flows).

**Dependencies**
- Depends on gettext/KDE i18n tooling (`kde-format`, `kde-kuit-format`) and runtime loading by portal components.
- String references map to C++/QML sources under `src/` (e.g., `screencast.cpp`, `remotedesktop.cpp`, `ScreenChooserDialog.qml`), so correctness relies on msgid/msgctxt alignment with upstream POT.

**Integration Role**
- Acts as locale layer between portal backend/UI logic and Danish end users.
- Critical in permission dialogs where wording affects consent decisions and security understanding.
- Supports mixed desktop/mobile picker surfaces (`kirigami-filepicker`) and Wayland-centric portal messaging.

**Risks**
- Outdated translation relative to POT can leave untranslated/fallback English in critical permission prompts.
- `fuzzy` translations may be semantically stale after source text changes.
- Security-sensitive phrasing (“Control input devices”, “special privileges”) can become ambiguous if untranslated or mistranslated.
- Plural/context mismatches could degrade clarity in shortcut/device count prompts.

**Study Notes**
- Prioritize review of empty/fuzzy entries in high-risk permission surfaces first: remote desktop/control, input capture, global shortcuts, USB device access, screen-share mode labels.
- Validate KUIT/markup-bearing strings (`<application>`, `<filename>`, `<shortcut>`, Markdown list markers) for correct placeholder and formatting preservation.
- Compare against current POT for removed/obsolete (`#~`) vs active messages to assess translation debt and drift.

