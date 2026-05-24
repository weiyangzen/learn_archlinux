# Research: sources/desktop/mutter/po/POTFILES.skip

Source group: `group-011579-3101776f02f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/po/LINGUAS`
- Purpose: Declares which locale catalogs are part of Mutter’s gettext translation set.
- Important symbols/configuration: One locale code per line; comment requires alphabetical sorting; includes variants like `be@latin`, `sr@latin`, `zh_*`.
- Dependencies: Consumed by gettext/Autotools translation tooling during `po` build/install.
- Integration role: Gates which `.po` files are expected/installed; if a locale is missing here, its translation may be ignored even if the `.po` exists.
- Risks:  
  - `ug ` appears to have trailing whitespace, which can cause subtle tooling mismatches depending on parser strictness.  
  - Manual sorted-list maintenance is error-prone as locales change.
- Study notes: Verify normalization (trim whitespace, sort check) in CI to prevent locale list drift.

### `sources/desktop/mutter/po/POTFILES.in`
- Purpose: Canonical list of source/UI/schema files scanned for translatable strings.
- Important symbols/configuration: Sorted path list; includes XML keybinding files, GSettings schemas, `mdk/*.ui` and C sources across core/backends/X11/Wayland.
- Dependencies: Used by `xgettext`/GNOME i18n tooling to generate/update POT and merge into locale `.po` files.
- Integration role: Defines i18n extraction surface; changes here directly affect msgid lifecycle.
- Risks:  
  - Missing files => untranslated UI text.  
  - Stale/removed paths => extraction warnings and potential translator confusion.  
  - Sort-order is manual.
- Study notes: Cross-check with current source tree and recently added modules (especially MDK and schema updates).

### `sources/desktop/mutter/po/POTFILES.skip`
- Purpose: Explicitly excludes trees from translation extraction.
- Important symbols/configuration: `clutter`, `cogl`.
- Dependencies: Read by gettext extraction pipeline alongside `POTFILES.in`.
- Integration role: Prevents pulling strings from vendored/third-party or intentionally untranslated components.
- Risks: Over-broad skips can hide strings that should be localized if ownership boundaries change.
- Study notes: Reconfirm these components are still external/non-user-facing in this repo layout.

### `sources/desktop/mutter/po/ab.po`
- Purpose: Abkhazian translation catalog for Mutter msgids.
- Important symbols/configuration: Header shows `POT-Creation-Date: 2022-09-20`; plural rule `nplurals=2`; many untranslated `msgstr ""`; contains `#, fuzzy` markers and a large noisy tail.
- Dependencies: GNU gettext runtime/compile chain (`msgfmt`, merge from POT).
- Integration role: Supplies localized strings at runtime when `LANG=ab`.
- Risks:  
  - Very low completion likely causes heavy English fallback.  
  - Large trailing fuzzy/noise block suggests catalog hygiene issues and possible merge artifact corruption.  
  - Header date indicates lag versus newer templates.
- Study notes: Run `msgfmt --check` and a cleanup pass (`msgattrib`/manual prune) before further translation work.

### `sources/desktop/mutter/po/am.po`
- Purpose: Amharic catalog, but appears to be legacy Metacity-era content rather than modern Mutter.
- Important symbols/configuration: Header references `Project-Id-Version: metacity`, old dates (2003/2005), legacy source paths (`../src/...`, GConf schemas), many obsolete/old msgids.
- Dependencies: Same gettext toolchain, but semantic alignment depends on current POT compatibility.
- Integration role: Likely historical carryover; unclear how much is still mapped to active Mutter msgids.
- Risks:  
  - High staleness: old domains/paths indicate poor match with current Mutter sources.  
  - Potential maintenance burden/noise for translators and CI checks.  
  - Fuzzy and untranslated entries reduce runtime quality.
- Study notes: Compare against current POT; likely needs major refresh or archival strategy if intentionally retained for history.

### `sources/desktop/mutter/po/ar.po`
- Purpose: Arabic translation catalog for current Mutter.
- Important symbols/configuration: Modern metadata (`POT-Creation-Date: 2025-06-20`, `PO-Revision-Date: 2025-07-11`), Arabic plural rule (`nplurals=6`), substantial coverage of current msgids; includes `#~` obsolete entries.
- Dependencies: gettext + GNOME translation workflow; bidi/RTL rendering behavior in UI.
- Integration role: Primary Arabic runtime localization for core compositor/UI strings and schema descriptions.
- Risks:  
  - Obsolete entry block increases file size/noise and can complicate review diffs.  
  - A few direction-sensitive terms (left/right/split) merit RTL QA to ensure intended semantics.
- Study notes: This is the healthiest catalog in this set; focus on incremental QA, pruning stale `#~` entries, and validating recent feature strings (experimental flags, Xwayland security options).

