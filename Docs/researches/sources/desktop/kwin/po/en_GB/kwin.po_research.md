# Research: sources/desktop/kwin/po/en_GB/kwin.po

Source group: `group-010994-502cab0e35c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/en_GB/kwin.po`

**Purpose**
- GNU gettext PO catalog for KWin’s British English locale (`Language: en_GB`).
- Maps source UI/runtime strings (`msgid`) to localized output (`msgstr`) across compositor core, input/debug UI, helpers, plugins, Wayland/X11 paths, and window actions.
- Even for English-to-English, this file carries terminology/style localization (for example `color` -> `colour`, `minimize` -> `minimise`) and tracks upstream string churn.

**Important symbols / configuration**
- Header metadata drives tooling and merge behavior:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2024-10-18`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.08.2`
- Core PO fields in use:
  - `msgctxt` for disambiguation (same text in different semantic contexts).
  - `msgid` source string, `msgstr` localized string.
  - `#, fuzzy` marks potentially outdated translations needing review.
  - `#~` marks obsolete/removed entries retained for history.
- Source references (`file.cpp:line`) indicate exact producer locations in KWin code for each string.

**Dependencies**
- Depends on KDE i18n/gettext extraction and runtime loading (KLocalizedString stack).
- Coupled to many KWin modules referenced in comments (Wayland backends, debug console, plugins, rules, UI `.ui/.qml` files).
- Consumed by build/install locale pipeline that compiles PO into binary catalogs (MO/GMO equivalent in KDE packaging flow).

**Integration role**
- User-visible text layer for KWin dialogs, menus, notifications, debug views, CLI help, plugin settings, and error paths.
- Critical for consistency across classic widgets (`.ui`), QML strings, and backend/runtime diagnostics.
- Serves as a change detector for upstream UI/API behavior shifts (new options, new errors, renamed actions).

**Risks / quality concerns**
- Multiple untranslated entries with empty `msgstr` (notably newer ICC/output-management/EIS/tablet/output-label strings) can fall back to source text unexpectedly.
- Many `fuzzy` entries indicate potential semantic drift after upstream `msgid` edits.
- `PO-Revision-Date` predates `POT-Creation-Date`, so catalog likely not fully synced to latest template.
- Large `#~` obsolete block increases maintenance noise; reviewers can miss active regressions.
- Terminology consistency risk (`window menu` vs older `window operations menu`, pointer/input wording updates, etc.) across related prompts.

**Study notes**
- Prioritize review of:
  - All `#, fuzzy` entries.
  - Empty `msgstr` entries.
  - Newly added security/privacy strings (input capture permissions, hide-from-capture actions).
- Validate pluralized entries and shortcut/action labels, since they directly affect UX clarity.
- Use source references to inspect intent before editing ambiguous strings; many entries are technically contextual (`V120`, compositor modes, output constraints).

