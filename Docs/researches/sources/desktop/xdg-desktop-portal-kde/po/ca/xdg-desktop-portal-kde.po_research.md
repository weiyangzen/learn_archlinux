# Research: sources/desktop/xdg-desktop-portal-kde/po/ca/xdg-desktop-portal-kde.po

Source group: `group-017683-5e3ac842b6a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/ca/xdg-desktop-portal-kde.po`

**Purpose**
- Catalan (`ca`) localization catalog for `xdg-desktop-portal-kde`.
- Translates user-facing permission/security UI across portal flows (app chooser, file picker, screencast, remote desktop, global shortcuts, USB, wallpaper, user info, etc.).

**Important symbols and configuration**
- GNU gettext PO metadata header defines project and locale behavior:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Uses KDE i18n markers:
  - `#, kde-format`, `#, kde-kuit-format`
  - `msgctxt` for disambiguation (`@title:window`, `@info`, `@action:button`, etc.).
- Placeholder/markup-bearing strings are common and must stay structurally identical:
  - Positional args `%1`, `%2`
  - KUIT/XML-like tags such as `<filename>`, `<application>`, `<shortcut>`, `<interface>`, `<command>`, `<nl/>`, `<emphasis>`.

**Dependencies**
- gettext PO tooling and KDE localization pipeline (e.g., Lokalize; header shows `X-Generator: Lokalize 25.04.0`).
- Source-string extraction from C++/QML files referenced in comments (`src/*.cpp`, `src/*.qml`).

**Integration role**
- Provides the Catalan text layer consumed at runtime by xdg-desktop-portal-kde dialogs/notifications.
- Critical for consent clarity in security-sensitive prompts (screen sharing, remote control, input capture, background execution).

**Risks**
- Functional risk if placeholders or markup are altered/omitted in translation (can break rendering or semantics).
- Consistency risk across similar prompts (tone/person, question style, imperative forms) in high-stakes permission dialogs.
- Some strings look potentially typo-prone/inconsistent and should be linguistically QA’d (example candidates visible in snippet).
- Contains obsolete entries (`#~ ...`), which are harmless but can add maintenance noise.

**Study notes**
- High-value review targets:
  - All permission/approval/deny language for unambiguous security meaning.
  - Pluralized shortcuts/devices/screens strings for Catalan grammar correctness.
  - “Unknown app” vs named app branches to ensure both read naturally.
- For future audits, diff against updated POT around the `POT-Creation-Date` to catch newly added or fuzzy/untranslated strings quickly.

