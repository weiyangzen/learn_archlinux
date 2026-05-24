# Research: sources/desktop/mutter/po/fa.po

Source group: `group-011590-8dd3e10c1d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/et.po`
- **Purpose:** Estonian localization catalog for Mutter UI strings (keybindings, GSettings descriptions, runtime errors, CLI/help text).
- **Important symbols/config:** Standard PO header (`Language: et`, `Plural-Forms: nplurals=2; plural=(n!=1);`), many `#, c-format` entries, multiple `#, fuzzy` markers, and some empty `msgstr` values.
- **Dependencies:** Generated from Mutter POT references (`data/*.xml`, `*.gschema.xml.in`, `src/**/*.c`); consumed through GNU gettext/msgfmt at build/runtime.
- **Integration role:** Supplies localized text for desktop behavior surfaces (navigation shortcuts, monitor/workspace settings, Wayland/X11 diagnostics).
- **Risks:** File is old (`POT-Creation-Date` 2018, `PO-Revision-Date` 2018), so drift is likely; fuzzy/untranslated entries can ship English strings; format placeholders (`%s`, `%d`) must stay exact.
- **Study notes:** Prioritize freshness audit against current POT and resolve fuzzy/blank entries first; check `msgfmt --check --statistics` for formatting and completion gaps.

## `sources/desktop/mutter/po/eu.po`
- **Purpose:** Basque localization for current Mutter (including newer core/Wayland settings and Mutter Development Kit UI strings).
- **Important symbols/config:** Up-to-date metadata (`POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-06`), `Plural-Forms: nplurals=2; plural=(n != 1);`, `msgctxt` used for monitor-name disambiguation, many `c-format` entries.
- **Dependencies:** Same gettext pipeline; tightly coupled to referenced schema/help strings plus `mdk/*` UI resources.
- **Integration role:** Provides production Basque UX text across compositor settings, runtime notices, and MDK tooling.
- **Risks:** Long technical schema translations are high-maintenance (keywords like `kms-modifiers`, `autoclose-xwayland` must remain semantically precise); regressions can come from subtle terminology drift rather than missing strings.
- **Study notes:** This file looks comparatively complete/current; focus review effort on technical accuracy of long Wayland/Xwayland security/config descriptions and any CLI option phrasing.

## `sources/desktop/mutter/po/fa.po`
- **Purpose:** Persian localization for Mutter + MDK surfaces, with legacy Metacity-era history retained as obsolete entries.
- **Important symbols/config:** Header indicates partial scope (`X-DamnedLies-Scope: partial`), current timestamps (`POT 2026-04-02`, revision 2026-04-27), RTL Persian text, extensive `c-format` usage (including locale-style integer forms like `%Id` in some strings).
- **Dependencies:** gettext/msgfmt validation; synchronized to the same XML/schema/C source references as other locale catalogs.
- **Integration role:** Enables Persian UI/diagnostic text for navigation, window/system actions, Wayland/Xwayland controls, and developer-kit UI.
- **Risks:** Partial-scope status suggests potential incompleteness; semantic inconsistencies exist (e.g., left/right split wording appears duplicated), plus typo risk in long technical prose; format-specifier correctness is critical to avoid runtime formatting faults.
- **Study notes:** Run a targeted QA pass for directional terms, technical security text, and placeholder integrity; then prune/ignore obsolete `#~` noise during active maintenance.

