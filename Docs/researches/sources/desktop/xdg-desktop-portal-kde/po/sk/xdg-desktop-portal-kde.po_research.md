# Research: sources/desktop/xdg-desktop-portal-kde/po/sk/xdg-desktop-portal-kde.po

Source group: `group-017721-66bf021d37aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/xdg-desktop-portal-kde/po/sk/xdg-desktop-portal-kde.po](/home/sansha/Github/learn_archlinux/sources/desktop/xdg-desktop-portal-kde/po/sk/xdg-desktop-portal-kde.po)

**Purpose**
- Slovak (`Language: sk`) gettext catalog for `xdg-desktop-portal-kde` UI text.
- Localizes security/permission dialogs and sharing flows (screen cast, remote desktop, USB, input capture, file picker, wallpaper, shortcuts).

**Important Symbols / Configuration**
- Standard PO structure: `msgid`, `msgstr`, `msgctxt`, plural blocks (`msgid_plural`, `msgstr[0..2]`).
- Plural rule is explicitly set: `nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`.
- KDE formatting markers appear heavily: `#, kde-format`, `#, kde-kuit-format`, plus inline tags like `<filename>`, `<command>`, `<application>`, `<interface>`, `<shortcut>`, `<nl/>`.
- Header metadata shows template freshness mismatch risk: `POT-Creation-Date: 2026-05-14` vs `PO-Revision-Date: 2024-03-24`.

**Dependencies**
- Depends on gettext/i18n pipeline (PO -> compiled translations at build/package time).
- Tied to KDE localization tooling/workflow (`X-Generator: Lokalize 24.02.1`, KDE translator/team metadata).
- String references map to C++/QML sources (`src/*.cpp`, `src/*.qml`), so source changes directly impact this file.

**Integration Role**
- Runtime text layer for portal permission UX; affects user trust/comprehension in high-sensitivity prompts.
- Covers both desktop and Kirigami/mobile picker surfaces, so it influences multiple UI paths.

**Risks**
- Many `msgstr` entries remain English or mixed-language, causing inconsistent UX and possible user confusion in permission dialogs.
- Security-critical wording (remote control, input capture, screen sharing) must be precise; mistranslation can change user consent behavior.
- Placeholder/tag integrity is critical; malformed or translated control syntax (`<...>`, markdown bullets noted as “do not translate”) can break rendering.
- Presence of `#, fuzzy` and many obsolete (`#~`) entries suggests maintenance drift and possible backlog.

**Study Notes**
- Prioritize audit of untranslated/mixed strings in active (non-`#~`) entries first.
- Validate pluralized security prompts and app-name interpolations (`%1`, `%2`) in Slovak grammar.
- Cross-check “do not translate” markdown/list-format strings for exact structural preservation.

