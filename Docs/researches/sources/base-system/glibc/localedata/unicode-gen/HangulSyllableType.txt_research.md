# Research: sources/base-system/glibc/localedata/unicode-gen/HangulSyllableType.txt

Source group: `group-002402-e2cdc4929e0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/localedata/unicode-gen/EastAsianWidth.txt`

- **Purpose**: Upstream Unicode UCD data file (`East_Asian_Width` property, Unicode 17.0.0) mapping code points/ranges to width classes used in East Asian text layout.
- **Important symbols/config**:
  - Width classes: `A`, `F`, `H`, `N`, `Na`, `W`.
  - Global default: `@missing: 0000..10FFFF; N`.
  - Special default exceptions documented for unassigned code points in major CJK ranges/planes defaulting to `W`.
  - Contains many ranges with category/name comments for traceability.
- **Dependencies**: Consumed as raw input by generator tooling (see `Makefile`: `UTF-8` target passes `-e EastAsianWidth.txt` to `utf8_gen.py`).
- **Integration role**: Provides width metadata for generating glibc’s Unicode-derived `UTF-8` charmap content.
- **Risks**:
  - Version skew with other Unicode inputs can create inconsistent generated output.
  - `A` (Ambiguous) handling is context-dependent in terminals/fonts; downstream behavior differences are common.
  - Misinterpreting documented default-`W` unassigned areas can cause width regressions for future code points.
- **Study notes**:
  - Treat as normative input; avoid manual edits.
  - When upgrading Unicode, verify width-sensitive regressions (especially emoji/CJK/ambiguous symbols) via `UTF-8-report`.

## `sources/base-system/glibc/localedata/unicode-gen/HangulSyllableType.txt`

- **Purpose**: Upstream UCD property file defining `Hangul_Syllable_Type` for Unicode 17.0.0.
- **Important symbols/config**:
  - Property classes: `L`, `V`, `T`, `LV`, `LVT`.
  - Global default: `@missing ... Not_Applicable`.
  - Explicit ranges for Jamo blocks and precomposed Hangul syllables (`AC00..D7A3`) split into `LV` and `LVT`.
  - Includes per-class totals (useful sanity markers).
- **Dependencies**: Used by `utf8_gen.py` via `-k HangulSyllableType.txt` in `Makefile`.
- **Integration role**: Supplies Hangul composition-class metadata needed while generating Unicode locale/charmap artifacts.
- **Risks**:
  - Off-by-one/range corruption in `LV` vs `LVT` blocks would break Hangul structural classification.
  - Unicode version mismatch with `UnicodeData.txt` can desync Hangul handling.
- **Study notes**:
  - This file is algorithm-aligned data; validate totals/range continuity during upgrades.
  - Keep it in lockstep with other UCD inputs for reproducible generation.

## `sources/base-system/glibc/localedata/unicode-gen/Makefile`

- **Purpose**: Manual regeneration/update driver for Unicode-derived glibc locale/charmap sources (not part of normal libc build).
- **Important symbols/config**:
  - `UNICODE_VERSION = 17.0.0` is the central upgrade knob.
  - Inputs: `UnicodeData.txt`, `DerivedCoreProperties.txt`, `EastAsianWidth.txt`, `HangulSyllableType.txt`.
  - Main outputs: `i18n_ctype`, `tr_TR`, `UTF-8`, several `translit_*` files.
  - Validation targets: `check-i18n_ctype`, `check-UTF-8` using generated report grep checks.
  - `install` copies generated files into `../locales` and `../charmaps`.
- **Dependencies**:
  - Python scripts (`gen_unicode_ctype.py`, `utf8_gen.py`, translit generators, compatibility check scripts).
  - External tools: `python3`, `wget`.
  - Existing locale files (`../locales/i18n_ctype`, `../locales/tr_TR`) are used as preservation bases.
- **Integration role**: Orchestrates end-to-end Unicode data download, generation, comparison, and deployment into glibc source tree paths used by real build tooling.
- **Risks**:
  - Process is manual; easy to skip `check`/`install` steps.
  - Downloads use `http` for UCD files (integrity/transport concerns vs HTTPS).
  - `install` overwrites destination files directly.
  - Check logic is grep-based; may miss nuanced semantic issues.
- **Study notes**:
  - Unicode upgrades should be done as a coordinated set: bump version, refresh downloads, regenerate all, run checks, then review reports.
  - Preserve-report workflow is important because `i18n_ctype`/`tr_TR` retain non-ctype content from existing files.

