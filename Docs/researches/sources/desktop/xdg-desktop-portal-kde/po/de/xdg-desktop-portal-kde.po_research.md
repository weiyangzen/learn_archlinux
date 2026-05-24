# Research: sources/desktop/xdg-desktop-portal-kde/po/de/xdg-desktop-portal-kde.po

Source group: `group-017687-528c4388880a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-kde/po/de/xdg-desktop-portal-kde.po`

**Purpose**
- German (`Language: de`) translation catalog for `xdg-desktop-portal-kde`.
- Provides localized UI text for permission/security-sensitive portal flows (screen sharing, remote control, input capture, USB access, app chooser, screenshots, wallpaper, background activity).

**Important symbols / configuration**
- Standard gettext PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language-Team`.
- Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);` (German singular/plural handling).
- KDE-specific flags and context usage:
  - `#, kde-format` / `#, kde-kuit-format` markers.
  - `msgctxt` used heavily to disambiguate same source text by UI role.
  - KUIT/XML-like placeholders (`<filename>`, `<application>`, `<shortcut>`, `<command>`, `<emphasis>`, `<nl/>`) must remain structurally intact.

**Dependencies**
- Depends on gettext tooling and KDE localization pipeline (PO compiled/merged from POT).
- Bound to source identifiers in C++/QML (`#: src/...`) and exact `msgid` matching from upstream strings.

**Integration role**
- Directly affects user-facing trust dialogs and consent prompts in portal mediation between sandboxed apps and desktop capabilities.
- Localization quality here influences clarity of high-impact security decisions (Allow/Forbid/Approve/Deny flows).

**Risks**
- Active fuzzy/incomplete entries exist:
  - `src/inputcapture.cpp:223` and `:224` marked `#, fuzzy`.
  - `src/inputcapture.cpp:225` has empty `msgstr` (untranslated).
- `PO-Revision-Date` (`2026-04-12`) is older than `POT-Creation-Date` (`2026-05-14`), implying new strings may still be pending review.
- Large `#~` obsolete block indicates churn; low runtime risk, but increases maintenance noise.

**Study notes**
- First pass should resolve current fuzzy + empty translations in input-capture setup notifications.
- Validate placeholder/tag integrity and pluralization with `msgfmt --check`.
- Review consistency of security-action wording (`Allow/Forbid/Approve/Deny`) across related dialogs for uniform UX/legal clarity.

