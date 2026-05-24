# Research: sources/desktop/xdg-desktop-portal-kde/po/he/xdg-desktop-portal-kde.po

Source group: `group-017698-766d3f4185c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/xdg-desktop-portal-kde/po/he/xdg-desktop-portal-kde.po](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal-kde/po/he/xdg-desktop-portal-kde.po)

**Purpose**
- Hebrew (`Language: he`) localization catalog for `xdg-desktop-portal-kde` UI and permission flows.
- Translates user-facing portal prompts for app chooser, file picker, screenshots, screencast, remote desktop, input capture, USB access, wallpaper, user info sharing, and background activity.

**Important symbols / configuration**
- Standard GNU gettext PO header with KDE metadata (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team, `X-Generator`).
- Hebrew plural rule is explicit and important: `nplurals=4; ...` (distinct forms for 1, 2, certain tens, other).
- Uses context markers (`msgctxt`) heavily to disambiguate identical English strings (button labels vs informational text).
- Contains format-sensitive tokens and markup that must be preserved: `%1`, `%2`, `<filename>`, `<application>`, `<shortcut>`, `<command>`, markdown-like list markers in some strings.
- Includes obsolete history entries (`#~`) and at least one prior `#, fuzzy` obsolete item.

**Dependencies**
- Consumed by KDE i18n/gettext tooling at build/runtime.
- Tied directly to source call sites referenced in comments (`src/*.cpp`, `src/*.qml`), especially permission/security dialogs.
- Depends on consistent behavior of KDE format handlers (`kde-format`, `kde-kuit-format`) for rich-text placeholders.

**Integration role**
- Localization layer for portal trust/consent UX in KDE on Wayland/X11 paths.
- Affects clarity of security-critical decisions (allow/deny, remote control, screen sharing scope, persistence across sessions).
- Cross-cuts both C++ backend-triggered dialogs and QML frontend components.

**Risks**
- Placeholder/markup corruption would break rendering or misstate permissions.
- Plural-form mistakes in Hebrew can produce incorrect/legal-sensitive wording in permission dialogs.
- Context collisions (`Open`, `Share`, `Allow`) can cause semantically wrong translations if `msgctxt` is ignored.
- Obsolete entries may mislead reviewers if mistaken for active strings.
- Security wording nuance risk: mistranslation can alter user consent understanding.

**Study notes**
- Review high-impact consent strings first: remote desktop, screencast, input capture, USB, user-info sharing.
- Verify all `%` placeholders and XML-like tags are preserved exactly in `msgstr`.
- Check pluralized entries with `msgstr[0..3]` for natural Hebrew in 1/2/many cases.
- Track terminology consistency across similar actions (`Allow`, `Deny`, `Share`, `Forbid`) to reduce user confusion.

