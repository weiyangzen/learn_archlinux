# Research: sources/desktop/gnome-shell/po/bn.po

Source group: `group-010252-5d6fb0b09a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/bg.po`

**Purpose**
- Bulgarian (`bg`) gettext catalog for GNOME Shell and bundled subprojects (extensions app/tool, gvc), translating UI, dialogs, notifications, keybinding labels, and CLI/help text.

**Important symbols/configuration**
- Standard PO header metadata is present and current-looking:
  - `Project-Id-Version: gnome-shell main`
  - `POT-Creation-Date: 2026-01-30`
  - `PO-Revision-Date: 2026-02-01`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses core gettext constructs heavily:
  - `msgctxt` for disambiguation (e.g., `search-result`, `title`, `button`)
  - plural blocks: `msgid_plural` + `msgstr[0/1]`
  - format flags: `javascript-format`, `c-format`, `no-c-format`
  - translator comments and source refs (`#: path:line`)

**Dependencies**
- GNOME gettext/i18n pipeline (`msgfmt`, PO merge/update flow).
- Upstream strings from GNOME Shell JS/C sources, schema XML, desktop files, and subprojects (`extensions-app`, `extensions-tool`, `gvc`).

**Integration role**
- Runtime localization for shell UX and system dialogs.
- Also localizes extension tooling CLI output and metadata shown in extension management UI.

**Risks**
- High string volume increases placeholder/format risk (`%s`, `%d`, `%H:%M` etc.).
- A few visible wording/consistency issues suggest QA debt (mixed language fragments, potentially awkward term choices).
- Any mismatch in format tokens or plural entries can cause runtime formatting errors or poor UX.

**Study notes**
- This file appears broadly complete and actively maintained.
- Prioritize QA passes on:
  - format-specifier integrity
  - terminology consistency across System/Extensions/Power/Screenshot domains
  - context-sensitive entries (`msgctxt`) and pluralized notifications.

---

## FILE: `sources/desktop/gnome-shell/po/bn.po`

**Purpose**
- Bengali (`bn`) gettext catalog for GNOME Shell and related subprojects; same functional surface as other locales (shell UI, login/session flows, networking, screenshoting, extensions tooling).

**Important symbols/configuration**
- Header indicates older template baseline:
  - `POT-Creation-Date: 2024-09-24`
  - `X-Generator: POEditor.com`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Extensive gettext markers:
  - many `#, fuzzy` entries
  - numerous empty `msgstr ""` (untranslated)
  - plural/context/format constructs (`msgid_plural`, `msgctxt`, `javascript-format`, `no-c-format`)
- Contains `#~` obsolete translations at end (historical leftovers).

**Dependencies**
- Same GNOME gettext toolchain and source extraction/merge process.
- Depends on up-to-date POT sync from GNOME Shell and subprojects.

**Integration role**
- Provides Bengali localization where translated; otherwise runtime falls back to source language for missing entries.

**Risks**
- Incomplete state is the main risk:
  - fuzzy strings may ship uncertain wording
  - untranslated strings produce mixed-language UI
  - older POT date suggests drift vs newer upstream strings/features
- Plural/format entries need careful validation to avoid incorrect grammar or formatting regressions.
- Terminology consistency is uneven across modules due to partial updates.

**Study notes**
- Treat this as a partially maintained catalog needing refresh.
- Recommended research focus:
  - clear fuzzy flags after review
  - fill untranslated high-visibility strings (login, system actions, notifications)
  - run strict placeholder checks and plural-form QA before release.

