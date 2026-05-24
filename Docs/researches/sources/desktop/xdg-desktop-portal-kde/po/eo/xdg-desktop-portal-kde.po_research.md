# Research: sources/desktop/xdg-desktop-portal-kde/po/eo/xdg-desktop-portal-kde.po

Source group: `group-017690-be306fc0bd1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/eo/xdg-desktop-portal-kde.po`

- **Purpose**
  - Esperanto (`eo`) localization catalog for `xdg-desktop-portal-kde` UI and permission prompts.
  - Maps English source strings (`msgid`) to translated strings (`msgstr`) across portal features (app chooser, screen sharing, remote desktop, USB, wallpaper, user info, shortcuts, file picker).

- **Important symbols / configuration**
  - PO metadata defines project and locale behavior:
    - `POT-Creation-Date: 2026-05-14`
    - `PO-Revision-Date: 2024-12-28`
    - `Language: eo`
    - `Plural-Forms: nplurals=2; plural=n != 1;`
  - Uses `msgctxt` heavily for disambiguation (button labels, tooltip text, title contexts).
  - Includes KDE markup-aware flags: `kde-format`, `kde-kuit-format` (strings contain tags like `<filename>`, `<application>`, `<shortcut>`, `<nl/>`, Markdown list markers).

- **Dependencies**
  - GNU gettext PO workflow (`msgid/msgstr`, plural entries, fuzzy flags).
  - KDE i18n extraction/format tooling (context + KUIT markup handling).
  - Source linkage to C++/QML via references like `src/*.cpp` and `src/*.qml`.

- **Integration role**
  - Runtime localization layer for KDE portal dialogs that gate sensitive capabilities (screen/input/remote/USB/user info/background activity).
  - Directly impacts clarity of consent and denial actions in security/privacy-critical flows.

- **Risks**
  - Multiple untranslated entries (`msgstr ""`) and plural blocks left empty, especially newer portal features.
  - Several `#, fuzzy` entries may be stale or semantically weak after source text changes.
  - Markup-sensitive strings risk breakage if translators alter required tags/placeholders (`%1`, `%2`, XML-like tags, Markdown `-` lines).
  - Temporal mismatch (`POT` newer than `PO` revision) suggests coverage lag for latest source strings.

- **Study notes**
  - Prioritize review of security-facing prompts first (Remote Desktop, Screen Sharing, Input Capture, USB, User Info, Wallpaper).
  - Validate Esperanto consistency for key action verbs (`Allow/Forbid/Share/Approve/Deny`) across dialogs.
  - Re-check pluralized shortcut/device messages for correct Esperanto grammar and filled plural forms.
  - Keep an eye on obsolete `#~` entries: useful for history but should not leak into active translation decisions.

