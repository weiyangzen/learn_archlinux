# Research: sources/desktop/mutter/po/sr@latin.po

Source group: `group-011613-7bf05a7eb622`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/sr.po` (Serbian, Cyrillic)

- **Purpose**: GNU gettext catalog providing Serbian (Cyrillic) UI strings for Mutter core, keybindings, Wayland/X11 options, monitor management, and MDK (Mutter Development Kit) dialogs.
- **Important symbols/config**: Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, `Plural-Forms`, `X-Generator`) plus many `#: source:line` references and some `msgctxt`/`c-format` entries (format placeholders must remain intact).
- **Dependencies**: Generated from Mutter POT templates and source references (`data/*.xml`, `*.gschema.xml.in`, `src/*`, `mdk/*`); consumed by gettext/libintl at runtime and by GNOME i18n build tooling.
- **Integration role**: Supplies localized labels/help for keyboard shortcuts, workspace/window actions, compositor CLI options, Xwayland security/scaling settings, and runtime status/error messages.
- **Risks**:  
  - Placeholder/format mismatch in `c-format` strings can cause runtime formatting errors.  
  - Terminology consistency risk across technical domains (Wayland/X11, compositor, monitor, luminance).  
  - Long schema-description strings are high-risk for drift when upstream options change.
- **Study notes**:  
  - This file appears up to date with newer Mutter schema/keybinding surface (includes luminance, input-capture cancel, Xwayland scaling).  
  - Good file for tracing current exposed user-facing features because it mirrors many active config keys.

## `sources/desktop/mutter/po/sr@latin.po` (Serbian, Latin script)

- **Purpose**: Latin-script Serbian translation catalog parallel to `sr.po`, covering Mutter/MDK strings and historical message backlog.
- **Important symbols/config**: Same PO structure, same plural form logic, extensive active entries plus a very large `#~` obsolete section preserving removed/old msgids.
- **Dependencies**: Same gettext + GNOME i18n pipeline as `sr.po`; additionally depends on translator maintenance to keep script variant aligned with current POT.
- **Integration role**: Provides script-variant localization for Serbian users preferring Latin script; should functionally mirror Cyrillic catalog for active strings.
- **Risks**:  
  - **Version skew**: header dates and line mappings differ from `sr.po`, indicating catalogs may track different upstream snapshots.  
  - **Content skew**: includes some options/text not present in `sr.po` sample (e.g., expanded experimental-feature list, X11 backend/replace options), so parity may be incomplete.  
  - **Quality risk** from very large obsolete block: increases maintenance noise and can hide real deltas.
- **Study notes**:  
  - Treat this file as both active localization and historical change log due to retained `#~` entries.  
  - For research, compare only non-obsolete entries when checking cross-script parity.

## `sources/desktop/mutter/po/sv.po` (Swedish)

- **Purpose**: Swedish localization catalog for Mutter, including keybinding labels, schema descriptions, MDK UI, and system/runtime messages.
- **Important symbols/config**: PO metadata with recent translator cadence; active entries include `msgctxt`, `c-format`, and references into schema/source files; also has a smaller obsolete tail.
- **Dependencies**: Same gettext/tooling chain; tied to Mutter XML/gschema/source string extraction.
- **Integration role**: Delivers Swedish UX text for desktop interaction surfaces (window/workspace navigation, compositor settings, Xwayland behavior, monitor workflows).
- **Risks**:  
  - Formatting-token safety (`%s`, `%d`) remains critical.  
  - Technical strings (security-related Xwayland settings) must stay semantically precise to avoid misleading configuration UI/help.
- **Study notes**:  
  - Compared with `sr@latin.po`, this file looks closer to a leaner, more current active set (fewer old retained messages).  
  - Useful baseline for identifying current upstream msgid set versus legacy churn in other locale files.

