# Research: sources/desktop/xdg-desktop-portal-kde/po/hi/xdg-desktop-portal-kde.po

Source group: `group-017699-2c0cfdf6d553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/hi/xdg-desktop-portal-kde.po`

**Purpose**
- Hindi (`hi`) gettext catalog for `xdg-desktop-portal-kde` UI/permission dialogs.
- Localizes user-facing strings across app chooser, file picker, screen sharing/casting, remote desktop/control, input capture, USB access, wallpaper, shortcuts, and related portal prompts.

**Important symbols/configuration**
- Standard PO header metadata: project id, bug URL, language/team, charset, generator (`Lokalize 24.08.2`).
- `Plural-Forms: nplurals=2; plural=(n!=1);` for Hindi plural selection.
- Uses `msgctxt` heavily to disambiguate same English strings by UI context.
- Mix of `kde-format` and `kde-kuit-format` entries; includes KUIT/markup placeholders (`<filename>`, `<command>`, `<application>`, `<shortcut>`, markdown list lines).
- Contains `fuzzy` flags and multiple empty `msgstr` values (untranslated items).
- Includes obsolete historical entries marked with `#~`.

**Dependencies**
- Consumed by KDE i18n/gettext tooling at build/runtime.
- Coupled to source msgids extracted from C++/QML files referenced in comments (e.g., `src/*.cpp`, `src/*.qml`).
- Quality depends on translator workflow/tools (Lokalize, KDE l10n process).

**Integration role**
- Part of portal trust/consent UX: these strings appear in security/privacy-sensitive permission dialogs.
- If untranslated/fuzzy, runtime typically falls back to source language (English), affecting localization completeness.
- Context/markup correctness is important to preserve meaning and rendering in rich-text UI.

**Risks**
- Catalog appears stale vs template: `POT-Creation-Date` is 2026-05-14 while `PO-Revision-Date` is 2024-12-15.
- Several critical prompts are still fuzzy/blank (e.g., global shortcuts, USB/device access, wallpaper prompts, remote desktop availability text).
- Placeholder/markup mistranslation risk in KUIT/markdown strings could break formatting or semantics.
- Some translations look semantically awkward for UI verbs (example pattern: imperative actions rendered as adjectival forms), which may reduce clarity in permission dialogs.

**Study notes**
- Prioritize reviewing all `fuzzy` and empty `msgstr` entries first, especially permission/security prompts.
- Validate placeholder preservation (`%1/%2`, XML-like tags, markdown ` - ` lines) with automated checks (`msgfmt --check` + KDE i18n QA).
- Reconcile style consistency for action buttons (imperative verb tone) and technical terms.
- Rebase/update against the latest POT to reduce drift and obsolete-string carryover.

