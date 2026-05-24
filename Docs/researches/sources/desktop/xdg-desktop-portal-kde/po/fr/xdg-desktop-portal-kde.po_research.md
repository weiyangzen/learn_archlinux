# Research: sources/desktop/xdg-desktop-portal-kde/po/fr/xdg-desktop-portal-kde.po

Source group: `group-017695-a87fbc1d6377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal-kde/po/fr/xdg-desktop-portal-kde.po`

**Purpose**
- French (`fr`) gettext catalog for `xdg-desktop-portal-kde` UI strings.
- Provides localized text for permission/security dialogs and portal UX flows (screen sharing, remote desktop, file picker, shortcuts, USB, wallpaper, input capture, etc.).
- Includes both active translations and obsolete historical entries (`#~`).

**Important symbols / configuration**
- Header metadata defines catalog behavior:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-15`
  - `Plural-Forms: nplurals=2; plural=(n > 1);` (French plural rule)
  - `X-Generator: Lokalize 26.04.1`
- Uses `msgctxt` heavily to disambiguate identical English strings by UI context.
- Uses KDE markup-aware formats (`kde-format`, `kde-kuit-format`) with placeholders/tags like `%1`, `%2`, `<filename>`, `<application>`, `<shortcut>`, `<command>`, `<nl/>`, `<emphasis>`.
- Pluralized entries use `msgid`/`msgid_plural` with `msgstr[0]` and `msgstr[1]`.

**Dependencies**
- Consumed by KDE i18n/gettext tooling at build/runtime.
- Coupled to source references in C++/QML (`src/*.cpp`, `src/*.qml`) and their exact placeholder/tag contracts.
- Depends on correct KUIT/Qt string formatting semantics.

**Integration role**
- Localization layer for portal permission prompts and system trust UX; directly impacts user comprehension in security-sensitive dialogs.
- Keeps parity with upstream template (`.pot`) updates through timestamped revision metadata.
- Obsolete block preserves prior strings for translator history/migration.

**Risks**
- Placeholder/tag integrity risk: mistranslating or altering `%1/%2` or XML-like tags can break rendering or meaning.
- Plural/context drift risk: incorrect plural or context mapping can produce awkward or wrong prompts.
- Security UX clarity risk: wording errors in allow/deny privilege dialogs can mislead user consent decisions.
- Potential translation anomaly visible in snippet: USB plural unknown-app string translates to “enregistrer les raccourcis” (register shortcuts) rather than device access, suggesting a likely copy/paste inconsistency to verify.

**Study notes**
- Prioritize validation of high-impact permission flows: Remote Desktop, Screen Sharing, Input Capture, Global Shortcuts, USB access.
- Run catalog QA checks (format placeholders, KUIT tags, plural completeness, fuzzy/obsolete review).
- Compare suspicious entries against `msgid` intent and neighboring locales before editing.


