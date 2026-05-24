# Research: sources/desktop/xdg-desktop-portal-kde/po/sl/xdg-desktop-portal-kde.po

Source group: `group-017722-6fb4e5922488`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/sl/xdg-desktop-portal-kde.po`

- **Purpose**: Slovenian (`Language: sl`) localization catalog for `xdg-desktop-portal-kde`, mapping English UI/security prompts (`msgid`) to Slovenian (`msgstr`) across portal dialogs and notifications.
- **Important symbols/configuration**:
- `msgctxt` is heavily used to disambiguate identical source strings by UI role (window title, button, tooltip, etc.).
- Plural handling is explicitly configured for Slovenian: `nplurals=4` with a custom `plural=` rule; pluralized entries use `msgid_plural` + `msgstr[0..3]`.
- Metadata pins catalog lifecycle and tooling: `POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2026-05-14`, `X-Generator: Poedit 3.9`.
- Format markers like `kde-format` / `kde-kuit-format` indicate KDE/KUIT placeholder and rich-text semantics (`%1`, `<filename>`, `<application>`, `<shortcut>`, markdown-like list lines).
- **Dependencies**:
- Generated/consumed by GNU gettext-style PO workflow plus KDE i18n tooling (`kde-format`, KUIT).
- Coupled to source call sites referenced in comments (e.g., `src/screencast.cpp`, QML dialogs), so source string/context changes directly affect translation validity.
- **Integration role**:
- Provides user-facing text for high-sensitivity permission flows: screen sharing, remote control, input capture, USB access, wallpaper setting, file picking, global shortcuts, background activity.
- Ensures consistent localized wording for security decisions (`Allow`, `Deny`, `Forbid Anyway`, restoration across future sessions).
- **Risks**:
- Placeholder/tag breakage risk if translators alter `%1` or KUIT/XML-like tags incorrectly, potentially causing runtime formatting issues.
- Security UX risk from subtle mistranslation in consent prompts, which can change user understanding of privileges.
- Staleness risk: `#~` obsolete entries show historical string churn; untranslated/new/fuzzy entries (not visible here) would degrade UX consistency.
- Minor linguistic consistency issues may persist across many repeated consent phrases due to distributed source locations.
- **Study notes**:
- For audits, prioritize entries tied to privilege escalation and data exposure (`remotedesktop*`, `screencast*`, `inputcapture*`, `userinfodialog*`, `UsbDialog.qml`).
- Validate plural forms and context-specific variants first (unknown app vs named app; singular vs plural device/shortcut counts).
- If updating source strings, keep `msgctxt` stable where possible to preserve translation reuse and reduce churn in PO files.

