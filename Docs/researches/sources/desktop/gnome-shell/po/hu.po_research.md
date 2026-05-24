# Research: sources/desktop/gnome-shell/po/hu.po

Source group: `group-010269-03f7ade8517f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/hu.po`

- **Purpose:** Hungarian (`hu`) gettext catalog for GNOME Shell UI, settings, dialogs, notifications, extension tooling, and subprojects (`extensions-app`, `extensions-tool`, `gvc`).
- **Important symbols/configuration:** Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`), `Plural-Forms: nplurals=2; plural=(n != 1);`, many `msgctxt` entries (e.g., `search-result`, `window-menu`), pluralized `msgid_plural` blocks, and format-marked entries (`javascript-format`, `c-format`, `no-c-format`).
- **Dependencies:** Generated from source-string extraction across GNOME Shell JS/C/XML/UI/schema files; consumed by gettext at runtime (compiled to `.mo`); tightly coupled to string IDs and placeholders in upstream sources.
- **Integration role:** Provides end-user Hungarian localization for shell core UX, login/session flows, accessibility, network/auth dialogs, screenshot/screencast flows, and extension management CLI/UI.
- **Risks:**  
  - Placeholder/context safety must stay exact (`%s`, `%d`, format order).  
  - A few strings appear semantically suspicious (example: `msgid "Search"` translated as `Oldalsáv`), which may degrade UX correctness.  
  - Large surface area increases regression risk when upstream adds/changes msgids.
- **Study notes:** High-coverage and recent (2026 timestamps). Best follow-up checks are `msgfmt --check` and targeted QA for high-impact flows (auth prompts, session/power dialogs, search labels, extension warnings).

## `sources/desktop/gnome-shell/po/ia.po`

- **Purpose:** Interlingua (`ia`) gettext catalog for GNOME Shell and related subprojects, same functional scope as other locale catalogs.
- **Important symbols/configuration:** Header includes Damned Lies metadata (`X-DL-*`), `Plural-Forms: nplurals=2; plural=(n > 1);`, many context-tagged and pluralized strings, plus translation-state markers like `#, fuzzy`.
- **Dependencies:** Same gettext extraction/compile pipeline as other locales; depends on stable msgids and correct format tokens from GNOME Shell JS/C/schema/UI definitions.
- **Integration role:** Supplies Interlingua UI text for shell components, extension workflows, system dialogs, and notifications; fallback to English where untranslated.
- **Risks:**  
  - Multiple untranslated `msgstr ""` and fuzzy entries indicate partial coverage.  
  - Some newly added strings (e.g., screen-time/break/brightness/network additions) are incomplete, likely causing mixed-language UI.  
  - Format-string integrity must be preserved when filling blanks.
- **Study notes:** This file is in active translation state (`X-DL-State: Translating`), with visible backlog. Priority should be resolving fuzzy/untranslated entries, then running `msgfmt --check` and a diff against current POT to quantify remaining gaps.

