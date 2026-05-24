# Research: sources/desktop/xdg-desktop-portal-kde/po/nl/xdg-desktop-portal-kde.po

Source group: `group-017712-b5fbeb9c433c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/nl/xdg-desktop-portal-kde.po`

**Purpose**
- Dutch (`Language: nl`) localization catalog for `xdg-desktop-portal-kde` UI/permission flows.
- Translates user-facing prompts for sensitive portal features: screen sharing, remote control, input capture, USB access, wallpaper changes, file/app chooser, shortcuts, and screenshots.

**Important symbols/configuration**
- PO metadata defines lifecycle and tooling: `POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2026-05-14`, `X-Generator: Lokalize 26.04.1`.
- Plural rules are explicit: `Plural-Forms: nplurals=2; plural=n != 1;` and used via `msgid_plural`/`msgstr[0..1]`.
- `msgctxt` is heavily used to disambiguate identical strings by UI role (`@title:window`, `@action:button`, tooltip/info contexts).
- KDE formatting markers must be preserved: `kde-format`, `kde-kuit-format`, XML-like tags (`<filename>`, `<application>`, `<shortcut>`, `<command>`, `<emphasis>`), and Markdown list markers in some strings.

**Dependencies**
- Gettext PO pipeline and KDE i18n extraction from referenced C++/QML sources (`src/*.cpp`, `src/*.qml`).
- Runtime integration depends on portal components that consume these keys (dialogs, notifications, chooser views).

**Integration role**
- Provides trust-critical wording for permission/consent dialogs in the KDE portal backend.
- Covers both classic portal APIs and newer flows (e.g., virtual output, background app usage, future session restore).

**Risks**
- Several translations appear semantically inconsistent with source intent, which is high risk for consent UX. Examples in this file include:
  - `No installed applications can open ...` translated as if an installed app *can* open it.
  - Mixed-language/grammar issues in user info permission text (`... by de application`), potentially reducing clarity.
  - Minor terminology inconsistency (`applicatie` vs `toepassing`, `actie/action`) across entries.
- Markup/placeholder integrity is critical; any broken `%1/%2`, tags, or list-prefix formatting can break UI rendering or meaning.
- Large obsolete block (`#~`) indicates churn; regressions can reappear if old strings are reintroduced without review.

**Study notes**
- Prioritize QA on security/permission-related strings (remote desktop, screen cast, input capture, USB, background activity).
- Run placeholder/tag consistency checks across all `kde-kuit-format` entries.
- Review obsolete entries as historical context only; ensure active strings match current source semantics and terminology standards.

