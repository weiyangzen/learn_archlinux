# Research: sources/desktop/xdg-desktop-portal/po/xdg-desktop-portal.pot

Source group: `group-017754-b0eac8ae8d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/po/ru.po`
- **Purpose**: Russian localization of portal permission dialogs and runtime error strings (background/camera/location/screenshot/wallpaper, dynamic launcher, settings, USB).
- **Important symbols/config**: Standard gettext header; `Plural-Forms` for Russian (`nplurals=3`), many `c-format` entries with `%s/%d/%x`; includes `#~` obsolete history.
- **Dependencies/integration**: Maps directly to `src/*.c` msgids and is loaded by gettext at runtime for `ru` locale.
- **Risks**: One `#, fuzzy` at `Given URI is invalid: %s` translated as “URL”; possible terminology drift (URI vs URL). Header has unusual SPDX comment line that looks malformed.
- **Study notes**: Good overall coverage and recent revision (2025-11); low-risk file except fuzzy cleanup and metadata hygiene.

## `sources/desktop/xdg-desktop-portal/po/sk.po`
- **Purpose**: Slovak localization for same portal surfaces.
- **Important symbols/config**: `Plural-Forms` Slovak (`nplurals=3`), many `#, fuzzy` flags, several empty `msgstr ""` (notably dynamic-launcher and USB strings).
- **Dependencies/integration**: Same gettext binding to source msgids; untranslated entries will fall back to English.
- **Risks**: High localization debt: old `PO-Revision-Date` (2020), many stale fuzzy strings, missing translations for newer features (dynamic launcher, USB).
- **Study notes**: Prioritize full merge with current POT, remove fuzzy flags after review, fill all empty `msgstr`.

## `sources/desktop/xdg-desktop-portal/po/sl.po`
- **Purpose**: Slovenian localization.
- **Important symbols/config**: `Plural-Forms` with 4 forms (Slovenian), almost complete coverage, one fuzzy entry on URI wording.
- **Dependencies/integration**: Runtime locale pack for `sl`; line refs show close tracking of current source.
- **Risks**: Quality risk in phrasing/grammar for a few strings (e.g., “%s zahteve ...” patterns) and fuzzy URI translated as URL.
- **Study notes**: Mostly healthy; focused linguistic QA pass should be enough.

## `sources/desktop/xdg-desktop-portal/po/sr.po`
- **Purpose**: Serbian (Cyrillic) localization.
- **Important symbols/config**: `Plural-Forms` with 4 forms, complete modern string set, consistent `c-format` handling.
- **Dependencies/integration**: Paired with source msgids; likely sibling of Latin variant for script-specific distribution.
- **Risks**: Low functional risk; keep in sync with `sr@latin.po` to avoid script variant divergence.
- **Study notes**: Recently updated (2026-04); good baseline file.

## `sources/desktop/xdg-desktop-portal/po/sr@latin.po`
- **Purpose**: Serbian Latin-script variant of `sr.po`.
- **Important symbols/config**: Same plural logic and message set as Cyrillic file; transliterated/translated equivalents.
- **Dependencies/integration**: Locale variant used where Latin Serbian is preferred; should track `sr.po` 1:1 semantically.
- **Risks**: Drift risk between script variants if future edits hit only one file.
- **Study notes**: Current and complete; maintain synchronized update workflow with `sr.po`.

## `sources/desktop/xdg-desktop-portal/po/sv.po`
- **Purpose**: Swedish localization.
- **Important symbols/config**: `Plural-Forms: nplurals=2`; broad coverage including dynamic-launcher errors; contains obsolete `#~` entries.
- **Dependencies/integration**: Standard gettext integration for `sv`.
- **Risks**: One fuzzy URI entry uses URL terminology; minor legacy clutter from obsolete strings.
- **Study notes**: Strong coverage and recent maintenance (2026-01); low-priority cleanup only.

## `sources/desktop/xdg-desktop-portal/po/tr.po`
- **Purpose**: Turkish localization.
- **Important symbols/config**: `Plural-Forms: nplurals=1`; complete translations across all active msgids.
- **Dependencies/integration**: Runtime `tr` locale via gettext; includes dynamic-launcher and USB coverage.
- **Risks**: Mostly linguistic/style consistency only (title-case prompt style vs sentence-case elsewhere), no obvious missing strings.
- **Study notes**: Healthy, current file (2026-03).

## `sources/desktop/xdg-desktop-portal/po/uk.po`
- **Purpose**: Ukrainian localization.
- **Important symbols/config**: Ukrainian 4-form plural config; many `#, fuzzy` flags; one empty translation (`Device not available`).
- **Dependencies/integration**: Falls back to English where untranslated; tied to same source msgids.
- **Risks**: Medium-high staleness risk (`PO-Revision-Date` 2024-08) and semantic drift in fuzzy entries.
- **Study notes**: Needs refresh against 2026 POT and targeted cleanup of fuzzy/missing entries.

## `sources/desktop/xdg-desktop-portal/po/xdg-desktop-portal.pot`
- **Purpose**: Canonical gettext template (source of truth msgids) for all locales.
- **Important symbols/config**: Placeholder header fields; empty `msgstr`; `#, c-format` and source references define formatting/runtime constraints for translators.
- **Dependencies/integration**: Generated from `src/*.c`; locale PO files should be merged from this template.
- **Risks**: Template header intentionally generic/fuzzy; if downstream PO files are not regularly merged, translation drift accumulates.
- **Study notes**: Use this file for translation completeness audits and CI checks (`msgmerge`/`msgfmt`).

## `sources/desktop/xdg-desktop-portal/po/zh_CN.po`
- **Purpose**: Simplified Chinese localization.
- **Important symbols/config**: `Plural-Forms: nplurals=1`; comprehensive translations, includes legacy `#~` history.
- **Dependencies/integration**: Runtime locale `zh_CN` through gettext; tracks dynamic-launcher/security prompts well.
- **Risks**: Low; mostly consistency preferences (terminology like “截图/截屏” mixed but understandable).
- **Study notes**: Recently updated (2026-03), strong maintenance quality.

## `sources/desktop/xdg-desktop-portal/po/zh_TW.po`
- **Purpose**: Traditional Chinese (Taiwan) localization.
- **Important symbols/config**: Older header (`PO-Revision-Date` 2022), many `#, fuzzy` entries, multiple empty `msgstr` for newer dynamic-launcher and USB strings.
- **Dependencies/integration**: Missing entries will display English in `zh_TW` environments.
- **Risks**: Highest staleness in this group; significant feature-era gaps and fuzzy legacy phrasing.
- **Study notes**: Requires full rebase from POT, complete untranslated blocks, then proofreading for modern UI terminology consistency.

