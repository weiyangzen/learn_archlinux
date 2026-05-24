# Research: sources/desktop/mutter/po/hr.po

Source group: `group-011594-6de17fbbf5eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/hr.po`

### Purpose
Croatian gettext catalog for Mutter UI/CLI/configuration strings: window management actions, schema descriptions, Wayland/X11 messages, runtime errors, and legacy Metacity-era text history.

### Important symbols / configuration
- PO header fields define locale behavior and provenance: `Language: hr`, `Plural-Forms: nplurals=3; ...`, `POT-Creation-Date: 2022-09-02`, `PO-Revision-Date: 2022-09-02`.
- Uses standard gettext markers: `msgid`/`msgstr`, `msgctxt`, `#, c-format`.
- Source references span `data/*.xml`, `*.gschema.xml.in`, and `src/*` C files.
- Very large `#~` obsolete block preserves removed strings; includes some `#, fuzzy` history.
- Placeholder-sensitive entries exist (`%s`, `%d`, quoted tokens like `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`).

### Dependencies
- Gettext/msgfmt toolchain for compilation/validation.
- Upstream Mutter POT extraction from XML schemas and C sources.
- Runtime consumers: GNOME/Mutter UI, keybinding labels, diagnostics, and settings descriptions.

### Integration role
- Provides Croatian localization for end-user visible Mutter behavior across navigation, display/workspace management, compositor startup flags, and X11/Wayland compatibility messaging.
- Bridges static metadata (schemas/keybindings) and runtime status/error output.

### Risks
- Catalog appears older than current upstream (2022 snapshot), so missing newer keys/features is likely.
- Large obsolete/fuzzy history increases maintenance noise and review difficulty.
- Format-token mismatch risk in translated `c-format` strings.
- Linguistic quality inconsistencies are visible in places (legacy wording/typos), which can reduce UX clarity.

### Study notes
- Prioritize active (non-`#~`) entries for functional coverage checks.
- Run strict format checks (`msgfmt --check-format`) before shipping.
- Compare against newer POT to quantify untranslated drift.
- Consider pruning or separately archiving obsolete segments for cleaner review cycles.

---

## FILE: `sources/desktop/mutter/po/hu.po`

### Purpose
Hungarian gettext catalog for current Mutter (and MDK strings), covering keybindings, gschema descriptions, Wayland/X11 security/scaling options, runtime diagnostics, and Mutter Development Kit UI text.

### Important symbols / configuration
- Header indicates active maintenance: `POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-01`, `Language: hu`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Includes newer domains not present in older catalogs:
  - MDK UI strings (`mdk/*.ui`, `mdk/*.c`).
  - Newer schema keys (for example per-output luminance, byteswapped-client control, Xwayland scale factor, input capture cancellation).
- Uses `msgctxt`, `#, c-format`, and source path mapping for traceability.

### Dependencies
- Gettext/msgfmt for validation/build.
- Mutter source extraction pipeline from schema XML, C code, and MDK UI definitions.
- GNOME runtime localization loading for Mutter/MDK surfaces.

### Integration role
- Supplies Hungarian text for both compositor-user features and developer tooling (MDK), making localization coverage broader than just window-manager UX.
- Supports security/compatibility setting discoverability through translated schema descriptions.

### Risks
- Expanded scope (core + MDK + advanced Wayland settings) raises regression surface for untranslated or placeholder-broken entries.
- Long technical schema descriptions are translation-sensitive; subtle terminology drift can mislead configuration intent.
- Placeholder integrity remains critical for formatted runtime messages.

### Study notes
- Treat this file as a near-current reference baseline for new Mutter keys.
- Validate format placeholders and long schema text wrapping during merges.
- If aligning other locales, diff against this file’s key set to detect feature-gap localization debt quickly.

