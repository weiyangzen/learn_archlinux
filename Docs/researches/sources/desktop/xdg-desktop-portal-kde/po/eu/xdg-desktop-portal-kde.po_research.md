# Research: sources/desktop/xdg-desktop-portal-kde/po/eu/xdg-desktop-portal-kde.po

Source group: `group-017693-4a5ed8bd528e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/eu/xdg-desktop-portal-kde.po`

### Purpose
Basque (`eu`) localization catalog for `xdg-desktop-portal-kde`.  
It provides translated UI/notification/prompt strings used by KDE portal dialogs and permission flows (file chooser, screen share, remote desktop, input capture, shortcuts, USB, wallpaper, screenshots, background activity, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-03-19`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.12.3`
- Translation structure features:
  - `msgctxt` is heavily used to disambiguate identical strings by UI context.
  - `msgid_plural` + `msgstr[0/1]` used for pluralized prompts.
  - KDE-specific markup-bearing strings (`kde-kuit-format`) include tags like `<application>`, `<interface>`, `<shortcut>`, `<filename>`, `<emphasis>`, `<command>`, `<nl/>`.
- Source mapping is embedded (`#: src/...`) to C++/QML call sites, aiding traceability.
- Obsolete strings are retained under `#~`, useful for history/migration review.

### Dependencies
- GNU gettext PO toolchain (merge/compile/QA lifecycle).
- KDE i18n conventions and KUIT markup expectations.
- Runtime consumers in `xdg-desktop-portal-kde` C++ and QML code paths referenced in comments.

### Integration role
This file is the Basque language pack input for the portal UI.  
At build/release localization stages, it is compiled and loaded so security-sensitive permission dialogs and status notifications appear in Basque for users in that locale.

### Risks / quality concerns
- Several entries are marked `#, fuzzy` (not finalized), especially around new Input Capture setup strings; these can ship with stale/incorrect wording if not resolved.
- Typo-like context string appears: `@title:nofication` (likely upstream msgctxt typo). If source changes later, translation matching may churn.
- Markup-bearing strings are fragile: incorrect tag handling can break rendering or semantics.
- `PO-Revision-Date` predates `POT-Creation-Date`; likely indicates template advanced after translation update, so untranslated/new strings may exist.
- Security/consent wording must remain precise; mistranslation can alter user understanding of granted privileges.

### Study notes
- Prioritize review of:
  - `fuzzy` entries,
  - all permission/privilege prompts (`remote desktop`, `input capture`, `screen sharing`, `USB`, `user info`),
  - pluralized actions and unknown-app vs named-app variants.
- Validate KUIT/placeholder integrity (`%1`, `%2`, XML-like tags) with automated `msgfmt --check` style checks.
- Compare active vs obsolete (`#~`) strings to understand feature evolution and potential terminology drift.


