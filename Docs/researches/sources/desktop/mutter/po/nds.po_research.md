# Research: sources/desktop/mutter/po/nds.po

Source group: `group-011604-e3b70af0b957`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/mr.po`
- **Purpose:** Marathi (`mr`) gettext catalog for Mutter UI/CLI strings (window actions, keybindings, schema descriptions, runtime errors, theme parser diagnostics).
- **Important symbols/configuration:** Standard PO header fields; `Plural-Forms: nplurals=2; plural=(n!=1);`; old extraction references like `../data/*.xml.in.h` and many `src/ui/theme*.c` diagnostics.
- **Dependencies:** Bound to upstream `msgid` values extracted from Mutter source/XML schema files; built via gettext tooling (`msgfmt`/`msgmerge` in normal GNOME localization flow).
- **Integration role:** Provides Marathi runtime text in GNOME Shell/Mutter for shortcuts, settings descriptions, monitor labels, and error dialogs.
- **Risks:** Dated snapshot (2014), many obsolete `#~` entries from Metacity-era strings, and likely terminology drift; translation quality inconsistencies/typos may affect UX clarity.
- **Study notes:** Treat as legacy-heavy catalog; prioritize validating active (non-`#~`) strings against current POT and re-review schema/help text first.

## `sources/desktop/mutter/po/ms.po`
- **Purpose:** Malay (`ms`) translation catalog for Mutter, including window/navigation strings, Wayland/Xwayland policy text, and schema documentation.
- **Important symbols/configuration:** `POT-Creation-Date: 2020-01-24`; `Plural-Forms: nplurals=2; plural=n != 1;`; includes experimental-feature keywords and Xwayland grab-access descriptions.
- **Dependencies:** Depends on current `msgid` continuity from `data/*.xml`, `data/*.gschema.xml.in`, and `src/*`; older `#~` block retains historical Metacity text.
- **Integration role:** Supplies Malay text for command-line options, keybindings, settings UI descriptions, and runtime notifications.
- **Risks:** Some wording/typo issues (e.g., inconsistent spellings) and likely stale feature descriptions versus newer Mutter; obsolete entries increase maintenance noise.
- **Study notes:** Run focused QA on active strings tied to security/Wayland behavior and experimental features, since those are most likely to drift semantically across releases.

## `sources/desktop/mutter/po/nb.po`
- **Purpose:** Norwegian Bokmål (`nb`) catalog for a very recent Mutter tree, including core compositor, Wayland, and Mutter Development Kit (MDK) UI strings.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-02`; includes newer keys like Xwayland extension toggles, endianness policy, scaling factor, input-capture cancellation, luminance settings, and MDK menus.
- **Dependencies:** Tracks modern source paths (`meta-context-main.c`, `meta-pad-action-mapper.c`, `mdk/*`, `meta-x11-display.c`) and current schema entries.
- **Integration role:** Primary localized surface for modern Mutter features and dev tooling UI in `nb` locale.
- **Risks:** Multiple untranslated active entries (`msgstr ""`) in newer Wayland/security/MDK strings will fall back to English; minor typo-level quality issues exist.
- **Study notes:** Highest-value target for completion is the currently-empty Wayland security/scaling schema texts and MDK labels, since they expose new functionality.

## `sources/desktop/mutter/po/nds.po`
- **Purpose:** Low German (`nds`) translation catalog from early Mutter period (Metacity-transition era).
- **Important symbols/configuration:** Very old header (`POT 2009`, `PO revision 2010`), legacy source references (`../src/...`, `mutter.schemas.in.h`, GConf-era prefs), and many untranslated active strings.
- **Dependencies:** Tied to obsolete code/layout conventions and deprecated config stacks (GConf, old schema paths), making direct reuse against modern POT fragile.
- **Integration role:** Historical localization artifact; if still built, coverage is partial and likely fallback-heavy.
- **Risks:** Significant staleness, high untranslated ratio, and mismatch with current Mutter architecture/features; can mislead maintainers about real locale readiness.
- **Study notes:** Best handled as a rebase candidate: regenerate via `msgmerge` against current POT, then triage high-frequency runtime strings before long-tail diagnostics.

