# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.localedata

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.localedata`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.localedata/chunk-823772c501c0-00001-of-00002_research.md` |
| 2 | 262144-377099 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.localedata/chunk-823772c501c0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-823772c501c0-00001-of-00002`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-823772c501c0-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.localedata`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Scope constraint followed: only this chunk was analyzed.

## 1) What this chunk is

This chunk is a historical **ChangeLog segment** for glibc localedata work. It records maintenance actions, not executable code itself. The entries are dated and contributor-tagged, with frequent Bugzilla references (`[BZ #...]`).

Observed coverage in this chunk:
- First visible entry header: `2017-08-31`.
- Last visible entry header in-range: `2003-12-03`.
- The chunk ends mid-entry, so this is not a complete logical tail for the last change block.

## 2) Visible APIs / interfaces / config surfaces

Because this is a ChangeLog, “APIs” are mostly implicit through referenced files and test targets.

### 2.1 Runtime-facing locale data interfaces (indirect)

Frequently modified locale categories (explicitly named in entries):
- `LC_MONETARY` (highest frequency in this chunk)
- `LC_TELEPHONE`
- `LC_ADDRESS`
- `LC_MESSAGES`
- `LC_TIME`
- `LC_NUMERIC`
- `LC_IDENTIFICATION`
- plus smaller counts for `LC_CTYPE`, `LC_COLLATE`, `LC_NAME`, `LC_PAPER`, `LC_MEASUREMENT`.

These categories influence standard libc locale behavior (formatting, collation, yes/no parsing, currency/time presentation, etc.) at runtime after locale generation/installation.

### 2.2 Explicitly mentioned C/library API symbols

Only one function-like runtime symbol is directly visible in this chunk text:
- `strfmon()`

The surrounding entries discuss currency-format spacing behavior and test-data adjustments around monetary formatting.

### 2.3 Build/test interfaces and targets referenced

The chunk references many test/build artifacts, indicating validation pathways, including:
- `tst-fmon*`, `tst-langinfo.sh`, `tst-locale.sh`, `tst-mbswcs*.{c,sh}`, `tst-numeric*`, `tst-rpmatch.sh`, `tst-sscanf.c`, `tst-strptime.c`, `tst-wctype.sh`, `tst-setlocale*.c`
- `tests-mbwc/*` test data and helpers
- `Makefile` updates (locale lists/targets/dependencies)

### 2.4 Configuration/data registry surfaces

Frequently changed registries and data sources:
- `SUPPORTED` and `localedata/SUPPORTED` (adding/removing locale+charmap combinations)
- `charmaps/*` (notably `UTF-8`, plus legacy charmaps)
- `unicode-gen/*` scripts and Unicode input data
- locale source files under `locales/*` and `localedata/locales/*`

## 3) Data model and content patterns visible in this chunk

### 3.1 Dominant data operations

The changelog entries repeatedly perform these data operations:
- Add new locale files and register them in `SUPPORTED`
- Normalize locale fields via `copy "<other-locale>"` reuse
- Fix field-level values (grouping, separators, `yesexpr/noexpr`, `abday/abmon`, `date_fmt`, country metadata)
- Charset/charmap maintenance (including `UTF-8` updates and Unicode-version sync)
- Collation/table corrections (including `iso14651_*` and script-specific updates)

### 3.2 Major repeated themes

- **CLDR alignment** appears multiple times (e.g., punctuation/country naming corrections).
- **Unicode pipeline refreshes** appear repeatedly via `unicode-gen/*` and regenerated artifacts.
- **Large-scale mechanical cleanups** occur in batches (e.g., replacing separators with NNBSP, removing redundant `LC_MONETARY` blocks via `copy` consolidation).
- **Locale expansion** through many `New file` + `SUPPORTED` additions.

### 3.3 Notable referenced data sources/dependencies (as documented by entries)

Entries mention dependency on:
- Unicode upstream data files (`UnicodeData.txt`, `EastAsianWidth.txt`, `DerivedCoreProperties.txt`)
- CLDR-derived decisions
- ISO/standards-oriented collation/charmap sources (`iso14651_*`)
- At least one entry explicitly cites external references (Wikipedia pages) for Indian numbering/currency rationale.

## 4) Control flow / process flow inferred from entries

Although no executable control flow is defined in the ChangeLog itself, a maintenance workflow is visible:

1. Update upstream inputs/rules (Unicode data, collation rules, locale category content).
2. Regenerate generated artifacts (`charmaps/UTF-8`, `locales/i18n`, transliteration files).
3. Adjust build files/targets as needed (e.g., generator Makefile targets/dependencies).
4. Update locale registry (`SUPPORTED`).
5. Update/repair tests and expected outputs (`tst-*`, `tests-mbwc/*`).

This is the dominant lifecycle reflected in the chunk.

## 5) Dependency map (visible in-range)

### 5.1 Internal dependencies

- `locales/*` files depend on shared templates and `copy` inheritance chains (e.g., many locales copying `hi_IN` `LC_MONETARY` data).
- `SUPPORTED` depends on consistency with locale source/charmap availability.
- `charmaps/UTF-8` and translit files depend on `unicode-gen/*` scripts and Unicode data inputs.
- Test expectations depend on locale/charmap semantics and formatting behavior.

### 5.2 External/standards dependencies

- Unicode release data and East Asian width categorization.
- CLDR conventions used as authoritative guidance for multiple locale field corrections.
- ISO/locale naming conventions and standard identifiers in several metadata changes.

## 6) Risks and quality concerns visible from this chunk

### 6.1 Data correctness risks

- Locale semantics are highly sensitive to small punctuation/spacing changes (`decimal_point`, thousands separators, NNBSP vs space, currency spacing). Regression risk is high for formatting consumers.
- `copy`-based deduplication reduces drift but can accidentally propagate wrong assumptions across many locales if base locale content is incorrect.

### 6.2 Collation/Unicode risks

- Script/collation changes (`iso14651_*`, stroke-based or script-specific rules) can alter sort order behavior globally for affected locales.
- Unicode regeneration pipelines can introduce broad behavior changes if generator logic or upstream data precedence changes.

### 6.3 Test/coverage risks

- Presence of numerous test updates indicates ongoing compatibility adjustments; any missing synchronized test update could mask regressions.
- This chunk includes multiple “revert/fix” cycles, suggesting prior instability in some locale fields (notably expressions and formatting).

### 6.4 Process/documentation risks

- Several entries are very terse (`Likewise`, batch edits), which can obscure exact per-locale semantic impact without inspecting corresponding source diffs.

## 7) Cross-chunk unresolved references

Because this is chunk `00001-of-00002`, unresolved items remain:

1. **Truncated final entry in this chunk**
- The last visible lines end mid-list (`* locales/pt_PT: Likewise.` then incomplete `* locales/`).
- The continuation and completion of this specific change block must be resolved from chunk `00002-of-00002`.

2. **Potential additional historical range**
- This chunk reaches back to 2003-12-03 but ends before completing that section; earlier/older entries may continue in next chunk depending on byte split.

3. **Full impact validation requires adjacent chunk**
- Batch updates (large “Likewise” lists, large-scale normalization) need second chunk context to ensure each block’s full file list and intent are captured.

## 8) Practical takeaways for repository research

- This file is a high-density audit trail for locale-data evolution, not an implementation unit.
- Most substantive behavior changes happen in referenced files (`locales/*`, `charmaps/*`, `unicode-gen/*`, `SUPPORTED`, tests), while this log captures rationale and grouping.
- For any per-locale root-cause investigation, use this chunk to identify date/BZ anchor points, then inspect the corresponding source files/commits.

### Chunk 2: `chunk-823772c501c0-00002-of-00002`

# Chunk Research Report

- Worker slot: 12
- Chunk id: `chunk-823772c501c0-00002-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.localedata`
- Byte range analyzed: `262144-377099` (inclusive start, exclusive end)
- Scope constraint followed: only this byte range was analyzed.

## 1) What this chunk is

This chunk is a historical `ChangeLog` segment for glibc localedata maintenance. It is not executable code; it is an audit trail of edits across locale sources, charmaps, repertoire maps, build rules, and test assets.

Observed date span inside this chunk:
- First full dated entry visible: `2003-11-23`
- Last dated entry visible: `1996-10-17`

Important boundary condition:
- The chunk starts with undated `Likewise` lines (e.g., `ro_RO: Likewise.`), so the first block is a continuation from chunk `00001-of-00002`.

## 2) Visible APIs / config / data surfaces

## 2.1 Runtime-facing libc APIs and behaviors (indirect, via tests and locale data)

Directly mentioned function/API names in this chunk include:
- `setlocale()`
- `nl_langinfo`
- `strcoll`
- `strxfrm`
- `wcwidth`

These appear via test updates and bug tests, indicating behavior-sensitive areas around locale selection, collation/transforms, and display width semantics.

## 2.2 Locale categories and semantic fields touched

Explicit locale category mentions include:
- `LC_MONETARY`
- `LC_TIME`
- `LC_COLLATE`
- `LC_NUMERIC`
- `LC_CTYPE`

Field-level examples from entries:
- `first_weekday`, `first_workday`
- currency symbols (`int_curr_symbol`)
- collation and sort order fixes
- charset and alias handling

## 2.3 Build/config interfaces

Key build/config surfaces referenced:
- `Makefile` (many rule/variable adjustments)
- `SUPPORTED` / `SUPPORTED-LOCALES`
- `install-locales` flow using `localedef`
- `I18NPATH`, `LOCPATH`, and `LANGUAGE` environment setup in tests/build
- `localedef` flags including `--alias-file` and `--prefix`

## 2.4 Data registries and source trees

Primary data surfaces changed across this range:
- `locales/*`
- `charmaps/*`
- `repertoiremaps/*`
- `tests/*`, `tests-mbwc/*`
- helper scripts (`gen-locale.sh`, `sort-test.sh`, `tst-*.sh`)

High-frequency files in this chunk include `SUPPORTED`, `Makefile`, and major locale/charmap definitions (e.g., `locales/ru_RU`, `locales/i18n`, `charmaps/GB18030`, `charmaps/UTF-8`).

## 3) Control flow and process flow inferred from entries

Although this is a changelog, repeated operational flow is clear:

1. Add or adjust locale/charmap data (`locales/*`, `charmaps/*`).
2. Register/rename installed locale tuples in `SUPPORTED`.
3. Update build/install rules (notably `install-locales`, locale lists, and dependency wiring).
4. Run/repair tests (`tst-*`, `tests-mbwc/*`, collation/transform checks).
5. Iterate based on regressions/bug reports (PR references and follow-up fixes).

Concrete control-flow-related changes visible:
- `Makefile ($(INSTALL-SUPPORTED-LOCALES))` updated to pass `--alias-file` to `localedef`.
- `install-locales` rule evolved multiple times (parallel install format changes, option handling, `--prefix`, switch removal).
- `gen-locale.sh (generate_locale)` changed to touch generated `LC_CTYPE` only after successful run.
- Test harness scripts updated to set environment for deterministic locale generation/execution.

## 4) Dependencies visible in this chunk

## 4.1 Internal dependencies

- `SUPPORTED` depends on consistency with actual `locales/*` and chosen `charmaps/*`.
- `Makefile` test/installation logic depends on `localedef` behavior and options.
- Test expected outputs depend on locale/charmap semantics (especially collation, numeric/monetary formatting, and width tables).
- `locales/i18n` and translit/charmap updates are tightly coupled to Unicode data revisions.

## 4.2 Tooling dependencies

- `localedef` is a central dependency for compile/install of locale data.
- Shell scripts (`tst-*.sh`, `sort-test.sh`, `gen-locale.sh`) mediate orchestration and environment setup.

## 4.3 Data/standards dependencies

- Unicode version synchronization is explicitly visible (3.0, 3.1, 3.2 era updates), including wide updates to `UTF-8`, `GB18030`, transliteration tables, and `locales/i18n` character classes.
- Charset alias ecosystems are maintained in charmaps and through `localedef` alias handling.

## 5) Risks and quality concerns

## 5.1 Behavioral regression risks

- Locale behavior is sensitive to small data edits (currency symbols, grouping, yes/no regex, date/time terms, collation entries).
- Renames like `no_NO` -> `nb_NO` and charset alias adjustments can break packaging scripts or assumptions in downstream systems.

## 5.2 Unicode/collation risks

- Large Unicode table updates (classification/width/mappings) can shift sorting, classification, or display width behavior for many scripts at once.
- Changes to `wcwidth` semantics and charmap `WIDTH` ranges can alter UI/terminal alignment and test baselines.

## 5.3 Build/test orchestration risks

- Frequent `Makefile` and script changes around `localedef` flags/environment imply fragility across toolchain versions and install contexts.
- Environment-variable-dependent behavior (`I18NPATH`, `LOCPATH`, `LANGUAGE`) can create non-reproducible failures if unset/mis-set.

## 5.4 Changelog granularity risk

- Many entries use `Likewise` batch notation. Without corresponding diffs, exact per-file semantic changes are not fully reconstructable from this file alone.

## 6) Unresolved cross-chunk references

1. Leading partial block is unresolved in isolation.
- Lines at chunk start are continuation-only (`...: Likewise.`) with no local header/introduction.
- The authoritative beginning of that change block is in chunk `chunk-823772c501c0-00001-of-00002`.

2. `Likewise`-heavy edits require prior context.
- Many grouped edits rely on a primary statement earlier in each block; when that statement appears outside this byte range, intent is partially implicit.

3. No forward chunk dependency remains.
- This is `00002-of-00002`, so there is no subsequent chunk to resolve trailing references.
- Historical references (bug IDs, contributors, prior files) remain external provenance, not intra-file chunk dependencies.

## 7) Practical research takeaways for this chunk

- This range captures substantial evolution of glibc localedata infrastructure from late 2003 back to 1996, including foundational introduction/evolution of `SUPPORTED` and `install-locales` flows.
- The strongest technical signal is not new API introduction but sustained refinement of locale datasets, Unicode/charmap mappings, and reproducible build/test orchestration around `localedef`.
- For implementation-level verification, this chunk should be used as an index into the referenced files (`locales/*`, `charmaps/*`, `Makefile`, test programs/scripts) rather than as a standalone source of exact behavior.
