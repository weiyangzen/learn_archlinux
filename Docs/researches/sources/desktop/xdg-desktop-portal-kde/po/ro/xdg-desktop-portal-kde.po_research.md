# Research: sources/desktop/xdg-desktop-portal-kde/po/ro/xdg-desktop-portal-kde.po

Source group: `group-017718-7d617686a0a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/ro/xdg-desktop-portal-kde.po`

### Purpose
Romanian (`ro`) localization catalog for `xdg-desktop-portal-kde`. It maps English UI/source strings (`msgid`) to Romanian translations (`msgstr`) for permission dialogs, file pickers, screen sharing/remote desktop prompts, shortcuts, USB access, wallpaper, and related portal UX.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields.
  - `Plural-Forms: nplurals=3; ...` defines Romanian plural logic (critical for `msgid_plural` entries).
  - `X-Generator: Lokalize`.
- Context disambiguation:
  - `msgctxt` heavily used (`@title:window`, `@action:button`, tooltip/info contexts) to keep same English text correctly translated by UI role.
- Markup-aware strings:
  - KUIT/XML-like tags appear in strings: `<filename>`, `<command>`, `<shortcut>`, `<application>`, `<interface>`, `<emphasis>`, `<nl/>`.
  - Markdown-preserving list lines in remote desktop privilege text (`" - ..."`), explicitly marked “do not translate” for the dash/list syntax.
- Obsolete history:
  - `#~` entries retain removed/legacy strings for translator context; not active at runtime.

### Dependencies
- GNU gettext PO tooling and KDE localization pipeline.
- Source references point to C++/QML in `src/*` (e.g., `screencast.cpp`, `RemoteDesktopDialog.qml`), indicating extraction from those files.
- Runtime formatting depends on KDE i18n/kde-format/kde-kuit rendering semantics.

### Integration Role
This file is compiled into locale artifacts and loaded when system/app language is Romanian. It is part of the portal’s trust-and-consent UX layer, so it directly affects user comprehension of high-sensitivity prompts (screen sharing, remote control, input capture, background activity, device access).

### Risks
- Placeholder/tag breakage risk if translators alter or omit markup tokens (`%1`, XML tags, Markdown bullets).
- Security UX risk: mistranslation in consent/deny wording can invert user intent or reduce clarity in privilege prompts.
- Pluralization risk if plural forms or plural entries are inconsistent with Romanian grammar.
- Drift risk: frequent portal feature additions can leave untranslated or fuzzy strings if PO not kept in sync with POT updates.

### Study Notes
- Prioritize review of strings tied to permissions/escalation flows (`Allow`, `Deny`, remote control/screencast/input capture descriptions).
- Validate that all `%1/%2` placeholders and KUIT tags are preserved exactly.
- Check plural entries for shortcut/device/seconds/video-stream counts.
- Obsolete (`#~`) entries are useful for evolution tracking but should not be treated as active behavior.

