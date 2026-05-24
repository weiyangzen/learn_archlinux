# Research: sources/desktop/mutter/po/or.po

Source group: `group-011607-cb2518b095a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/oc.po`

- **Purpose:** Occitan (`oc`) gettext catalog for Mutter UI strings, keybinding labels, GSettings schema descriptions, CLI options, runtime errors, monitor naming, and MDK (Mutter Development Kit) UI text.
- **Important symbols/configuration:** Standard PO header fields (`Project-Id-Version`, `Plural-Forms: nplurals=2; plural=(n > 1);`, `Language: oc`, `POT-Creation-Date: 2026-02-27`). Uses `msgctxt` for disambiguation and keeps many `c-format` entries (`%s`, `%d`) that must preserve placeholders.
- **Dependencies:** Generated from source references across `data/*.xml`, `data/*.gschema.xml.in`, `src/core/*`, `src/backends/*`, `src/x11/*`, `src/wayland/*`, and `mdk/*`; consumed by gettext/libintl at build/runtime.
- **Integration role:** Provides localized strings shown in GNOME Settings keybinding UIs, Mutter runtime diagnostics, Wayland/Xwayland option descriptions, and MDK menus/dialogs.
- **Risks:** Translation correctness can affect UX clarity for security-sensitive settings (Xwayland grabs, byteswapped clients). Placeholder or context mistakes can break formatted output. Large experimental-feature description block is high-maintenance and may drift when keywords change upstream.
- **Study notes:** This file appears actively maintained (2026 timestamps, modern schema keys like luminance and Xwayland scaling). Includes obsolete historical entries (`#~`) useful for migration/history analysis but not active runtime strings.

## FILE: `sources/desktop/mutter/po/or.po`

- **Purpose:** Oriya/Odia (`or`) gettext catalog for older Mutter/Metacity-era strings, including window management actions, schemas, CLI/runtime errors, and extensive theme parser diagnostics.
- **Important symbols/configuration:** PO header is dated 2014 (`POT-Creation-Date: 2014-09-15`, `Plural-Forms: nplurals=2; plural=(n!=1);`). Contains legacy source refs (`../data/*.xml.in.h`, older `src/ui/theme*.c` paths), `c-format` entries, and some `#, fuzzy` markers indicating uncertain translations.
- **Dependencies:** Tied to older source tree layout and legacy gettext extraction outputs (`.xml.in.h` intermediates). Depends on gettext plural handling and strict format-token preservation.
- **Integration role:** Serves as legacy localization coverage; likely used when building older Mutter snapshots or as historical translation base for later updates.
- **Risks:** High staleness risk versus current Mutter code: missing newer strings, outdated bug tracker URL format, and legacy Metacity terminology. `fuzzy`/obsolete sections can reduce translation quality if reused without review. Old path references indicate possible mismatch with modern extraction pipelines.
- **Study notes:** Strong signal this file is not synchronized with current upstream (contrast with `oc.po` 2026 freshness). If repo goal is current Arch/Linux desktop stack research, this file is best treated as historical localization debt and migration candidate.

