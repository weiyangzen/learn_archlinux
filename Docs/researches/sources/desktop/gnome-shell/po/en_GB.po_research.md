# Research: sources/desktop/gnome-shell/po/en_GB.po

Source group: `group-010259-5a6331e4f603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/en_GB.po`

- **Purpose**
  - British English localisation catalog for GNOME Shell and related subprojects (core shell JS/C, extensions app/tool, gvc).
  - Maps upstream `msgid` strings to `msgstr` variants with UK conventions (`dialogue`, `favourite`, `authorise`, `aeroplane`, `metres`, etc.).

- **Important symbols/configuration**
  - Header metadata is current for mainline: `POT-Creation-Date: 2026-03-06`, `PO-Revision-Date: 2026-03-08`, `Language: en_GB`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses context and format-sensitive markers extensively: `msgctxt`, `#, c-format`, `#, javascript-format`, `#, no-c-format`.
  - Includes localisation-sensitive formatting strings (`%H:%M`, `%-d %B %Y`, `%d/%m`) and search keyword token lists (`a;b;c` style).

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, PO merge/update flow) and GNOME translation infra (Damned Lies metadata fields).
  - Runtime consumers across many modules referenced in comments (`js/ui/*`, `src/*`, `subprojects/extensions-*`, `subprojects/gvc/*`).

- **Integration role**
  - Central UI text source for shell menus, auth/network dialogs, accessibility labels, screenshot/recording flows, session actions, and extension management UX.
  - Also localises CLI/help output for `extensions-tool` subcommands and options.

- **Risks**
  - High placeholder-safety surface area (`%s/%d/%u`, plural pairs, context-bound strings); accidental edits can break runtime formatting.
  - Search keyword lines and accelerator markers (`_Cancel`, etc.) are semantically sensitive; mistranslation can reduce discoverability or conflict with shortcuts.
  - Broad file scope means even small PO conflicts can affect multiple independently built subprojects.

- **Study notes**
  - Treat this file as near-reference locale for English variants and terminology consistency.
  - For maintenance, prioritize automated checks: format placeholder validation, plural-form checks, and msgmerge drift checks against latest POT.
  - Track upstream string churn in `gschema`, `extensions-tool`, and shell JS areas; this file shows frequent cross-module additions.

---

## `sources/desktop/gnome-shell/po/eo.po`

- **Purpose**
  - Esperanto localisation catalog for GNOME Shell ecosystem, covering the same broad module set as `en_GB.po`.
  - Provides full UI/CLI translation plus retained obsolete history (`#~` entries).

- **Important symbols/configuration**
  - Header indicates older template baseline and partial scope: `POT-Creation-Date: 2025-09-13`, `PO-Revision-Date: 2025-09-14`, `X-DamnedLies-Scope: partial`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1)`.
  - Uses `msgctxt`, format annotations (`c-format`, `javascript-format`, `no-c-format`), and plural blocks throughout.
  - Contains translator comments and legacy/obsolete translation backlog (`#~ msgid/...`), useful for terminology history.

- **Dependencies**
  - Same gettext/GNOME l10n pipeline dependencies as other locale files.
  - Tight coupling to source string stability in shell JS/C, extension manager UIs, and extensions CLI command text.

- **Integration role**
  - User-facing Esperanto strings for core shell actions, notifications, system dialogs, networking/auth, accessibility, date/time formats, and extension workflows.
  - Contributes locale-specific calendar/day abbreviations and date phrasing conventions.

- **Risks**
  - **Version drift risk** vs newer POT (older header date than en_GB) can imply missing/new strings outside this snapshot.
  - **Partial-scope risk** (`X-DamnedLies-Scope: partial`) suggests incomplete coverage is possible.
  - Presence of many obsolete entries increases maintenance noise and can hide active-string regressions during review.
  - Same placeholder/format sensitivity risk as other PO files; mistranslated format tokens would be high impact.

- **Study notes**
  - Prioritize sync audit against current POT to quantify untranslated/new entries.
  - Run strict `msgfmt --check` style validation for format placeholders and plural completeness.
  - Review consistency of technical terms (extensions, power/network terms, shell action verbs) because this file spans UI, CLI, and historical translation layers.

