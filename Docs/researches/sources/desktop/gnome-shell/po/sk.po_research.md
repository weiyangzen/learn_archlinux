# Research: sources/desktop/gnome-shell/po/sk.po

Source group: `group-010289-b1e5859e6980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/gnome-shell/po/sk.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/po/sk.po)

- **Purpose**: Slovak gettext catalog for GNOME Shell core UI plus bundled subprojects (`extensions-app`, `extensions-tool`, `gvc`), covering desktop UI, login/session flows, settings labels, notifications, and CLI/help text.
- **Important symbols/configuration**: PO header metadata (`POT-Creation-Date`, `PO-Revision-Date`, `Language: sk`), Slovak plural rule (`nplurals=3`), extensive `msgctxt` usage, `msgid_plural` blocks, source references (`#:`) into JS/C/XML/schema files, translator notes, and many obsolete `#~` entries. `X-DamnedLies-Scope: partial` indicates non-full translation scope.
- **Dependencies**: Gettext/msgfmt pipeline; GNOME Shell i18n lookup; exact compatibility with format tokens (`%s`, `%d`, `%H:%M`, `no-c-format`, `javascript-format`); source string keys from GNOME Shell and subprojects.
- **Integration role**: Runtime localization layer for Slovak users across shell UI, GDM dialogs, network/auth prompts, screenshot/recording UX, extension management GUI/CLI, and schema descriptions shown in settings tooling.
- **Risks**: Placeholder mismatch risk in formatted strings; plural-form mistakes can break grammar; partial scope can leave untranslated fallback English; inconsistent terminology across modules (e.g., same concept rendered differently); stale obsolete entries can hide drift during rebases.
- **Study notes**: High-value review areas are security/authentication prompts and command/help text accuracy. Search keyword strings (semicolon-delimited) should be validated for discoverability and token boundaries.

## FILE: [sources/desktop/gnome-shell/po/sl.po](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/po/sl.po)

- **Purpose**: Slovenian gettext catalog for the same GNOME Shell surface area (core shell + extensions subprojects), with broad coverage of end-user UI and developer/admin-facing strings.
- **Important symbols/configuration**: Header shows current sync (`POT-Creation-Date: 2026-05-18`), Slovenian plural rule (`nplurals=4`), widespread `msgctxt` and plural blocks, and formatter flags (`javascript-format`, `c-format`, `no-c-format`). No `partial` scope marker is present.
- **Dependencies**: Same gettext and GNOME runtime dependencies; strict coupling to source string IDs and formatting placeholders; dependence on stable source references in JS/C/schema/UI XML/C files.
- **Integration role**: Supplies Slovenian UX text for shell navigation, accessibility, networking, power/session dialogs, extension lifecycle management, and extensions-tool command output/options.
- **Risks**: Complex 4-form plural handling increases regression surface; token/format inconsistencies (including time/date format specifiers and punctuation variants) can cause runtime or UX defects; a few strings appear semantically questionable in-context and should be QA-reviewed against upstream English intent.
- **Study notes**: Prioritize validation of pluralized notifications, command verbs in extensions-tool (enable/disable/reset semantics), and context-sensitive short labels used in quick settings/search where mistranslation has high usability impact.

