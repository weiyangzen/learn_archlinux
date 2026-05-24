# Research: sources/desktop/gnome-shell/po/uz.po

Source group: `group-010297-66f3419edbf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/uk.po`

- **Purpose:** Ukrainian localization catalog for GNOME Shell (`Language: uk`), covering core shell UI, GDM login flow, quick settings, network dialogs, screenshots/screencasts, accessibility, extensions app/tool, and related subprojects.
- **Important symbols/configuration:** Standard gettext PO structure (`msgid`/`msgstr`), context-aware entries (`msgctxt`), pluralized entries (`msgid_plural` + `msgstr[0..3]`), and format flags (`javascript-format`, `c-format`, `no-c-format`). Header uses `Plural-Forms: nplurals=4` with Ukrainian plural rule and recent sync metadata (`POT-Creation-Date`/`PO-Revision-Date` 2026-05-18).
- **Dependencies:** Bound to upstream source keys referenced via `#:` paths (e.g., `js/ui/*`, `data/*.gschema.xml.in`, `src/*.c`, `subprojects/extensions-*`, `subprojects/gvc`). Runtime dependency is gettext locale loading in GNOME Shell and companion tools.
- **Integration role:** Acts as the user-facing language layer across multiple binaries/modules (shell process, extension manager app, extensions CLI), so string consistency affects both desktop UX and command-line help/output.
- **Risks:** High placeholder sensitivity (`%s`, `%d`, `%H:%M`, `%OB`, `%V`); any mismatch can cause runtime format issues. Long catalog breadth increases drift risk when upstream keys change. Presence of obsolete (`#~`) history indicates churn and potential carryover inconsistencies.
- **Study notes:** Prioritize automated validation (`msgfmt --check --check-format`), review plural/context entries first, then audit high-impact flows (auth, shutdown, network, screenshot). Track fuzzy/legacy artifacts and verify terminology consistency for repeated UI actions.

## `sources/desktop/gnome-shell/po/uz.po`

- **Purpose:** Uzbek (Latin) localization catalog for GNOME Shell (`Language: uz`), broadly covering the same shell/UI/system surfaces as other major locales.
- **Important symbols/configuration:** Header defines `Plural-Forms: nplurals=1; plural=0;` (single plural form), uses contextual keys (`msgctxt`), formatted strings (`%s/%d` and date/time tokens), and includes at least one explicit fuzzy-marked item (`#, fuzzy` near `USERNAME`), plus obsolete `#~` entries.
- **Dependencies:** Same gettext + GNOME source-key coupling as other PO files; entry references span `data/`, `js/`, `src/`, and extension subprojects. This file is keyed to a different template snapshot (`POT-Creation-Date: 2025-10-10`), indicating version skew relative to newer catalogs.
- **Integration role:** Provides full-locale UX for desktop/session/login/settings/network/extension tooling; participates in both graphical and CLI text surfaces.
- **Risks:** Elevated quality risk from fuzzy entries, uneven translation style/terminology, and some strings that appear semantically awkward or literal. Format-token integrity remains critical (`javascript-format`, `c-format`, `no-c-format`). Version skew can leave untranslated/newer msgids missing until next merge.
- **Study notes:** Run strict format and completeness checks (`msgfmt --check-format`, fuzzy/untranslated reports), then manually review critical workflows (auth prompts, shutdown/restart, error dialogs). Reconcile with latest POT to reduce drift, and standardize recurring terms (System/Dash/Overview/Power actions) for consistency.

