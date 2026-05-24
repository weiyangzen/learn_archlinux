# Research: sources/base-system/glibc/localedata/charmaps/NF_Z_62-010_1973

Source group: `group-002381-543a38e10d1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `NATS-DANO`
- **Purpose:** 7-bit Nordic NATS variant (alias `ISO-IR-9-1`) mapping bytes to Unicode for Danish/Norwegian-oriented interchange.
- **Important symbols/configuration:** `UE018` at `0x40` and `UE019` at `0x60` (“Unit space” placeholders); `0x22/0x23` are `«/»`; `0x5B-0x5D` are `Æ Ø Å`; `0x5E` is `■`; `0x7E` is en dash.
- **Dependencies:** glibc charmap syntax (`code_set_name`, aliases, `CHARMAP` table) and Unicode code point naming.
- **Integration role:** Provides iconv/localedef mapping data for this legacy coded set.
- **Risks:** Placeholder private-use codes (`UE018/UE019`) and non-ASCII punctuation swaps can break assumptions in ASCII-centric tooling.
- **Study notes:** Compare directly with `NATS-SEFI`; the key regional difference is `Æ/Ø` vs `Ä/Ö` slots.

## `NATS-DANO-ADD`
- **Purpose:** Supplement/repertoire mnemonic map for NATS-DANO family (alias `ISO-IR-9-2`), not a standalone full base alphabet map.
- **Important symbols/configuration:** Declares `repertoiremap: mnemonic,ds`; mnemonics like `<A!>`, `<D//>`, `<TH>`; many symbolic names map with `/x00` while pointing to Unicode characters.
- **Dependencies:** Depends conceptually on base NATS tables and glibc mnemonic repertoire handling.
- **Integration role:** Adds alternative symbolic names and additional-character mnemonics for conversion/localedef workflows.
- **Risks:** `/x00` entries and duplicates are easy to misread as real byte encodings; byte collisions exist by design in mnemonic layers.
- **Study notes:** Contrast with `NATS-SEFI-ADD`; these two swap which Nordic letters occupy the extension positions.

## `NATS-SEFI`
- **Purpose:** 7-bit NATS Swedish/Finnish variant (alias `ISO-IR-8-1`).
- **Important symbols/configuration:** Keeps `UE018/UE019` unit-space placeholders; `0x5B-0x5D` are `Ä Ö Å`; `0x7B-0x7D` are `ä ö å`; `0x7E` is en dash.
- **Dependencies:** Standard glibc charmap + ECMA registry source conventions.
- **Integration role:** Regional ISO646-like mapping for Swedish/Finnish data paths.
- **Risks:** Non-ASCII reassignment at bracket-like positions and PUA unit spaces can cause display/conversion surprises.
- **Study notes:** Primary delta from DANO variant is `Ä/Ö` vs `Æ/Ø`.

## `NATS-SEFI-ADD`
- **Purpose:** Supplemental mnemonic repertoire for NATS-SEFI (alias `ISO-IR-8-2`).
- **Important symbols/configuration:** `repertoiremap: mnemonic,ds`; adds mnemonics for `AE/O//`, diacritics, thorn, and many named control/punctuation symbols.
- **Dependencies:** Intended to pair with base NATS-SEFI mapping and glibc repertoire parsing.
- **Integration role:** Improves mnemonic/symbolic lookup coverage in locale/conversion tooling.
- **Risks:** Dense aliasing and many `/x00` lines can confuse maintenance and validation.
- **Study notes:** Mirror structure of `NATS-DANO-ADD` with swapped Nordic letter assignments.

## `NC_NC00-10`
- **Purpose:** Cuban national ISO646 variant (`CUBA`, `ISO646-CU`, `ISO-IR-151`).
- **Important symbols/configuration:** `0x24` = currency sign; `0x5B` inverted exclamation; `0x5C` `Ñ`; `0x5E` inverted question; `0x7B` acute accent; `0x7C` `ñ`; `0x7E` diaeresis.
- **Dependencies:** ECMA registry mapping + glibc charmap loader.
- **Integration role:** Legacy Spanish/Cuban 7-bit text compatibility.
- **Risks:** Major punctuation-slot remaps break bracket/ASCII expectations.
- **Study notes:** Good example of ISO646 national replacement strategy in practice.

## `NEXTSTEP`
- **Purpose:** NeXTSTEP 8-bit encoding (alias `NEXT`), ASCII base + large upper-half extension.
- **Important symbols/configuration:** `0x80-0xFD` includes Latin diacritics, typographic quotes, ligatures (`fi/fl`), symbols, and punctuation.
- **Dependencies:** glibc charmap support for single-byte extended sets.
- **Integration role:** Conversion compatibility for historic NeXT/OpenStep text data.
- **Risks:** Not identical to ISO-8859-1/CP1252; relying on “Latin-1-like” assumptions causes mojibake.
- **Study notes:** Verify special slots (ligatures, dashes, fraction slash) when debugging old document imports.

## `NF_Z_62-010`
- **Purpose:** French national ISO646 variant (`ISO646-FR`, `FR`, `ISO-IR-69`).
- **Important symbols/configuration:** `0x23` pound sign; `0x40` `à`; `0x5B` degree; `0x5C` `ç`; `0x5D` section sign; `0x60` micro sign; `0x7B/0x7C/0x7D` = `é/ù/è`.
- **Dependencies:** ECMA registry profile and glibc mapping engine.
- **Integration role:** Legacy French 7-bit text interchange.
- **Risks:** Reassigned punctuation bytes can corrupt code/data that assumes invariant ASCII.
- **Study notes:** Compare with 1973 revision for subtle but important slot differences.

## `NF_Z_62-010_1973`
- **Purpose:** Earlier 1973 French variant (`ISO646-FR1`, `ISO-IR-25`).
- **Important symbols/configuration:** Largely same as modern `NF_Z_62-010`, but `0x60` is grave accent (not micro sign).
- **Dependencies:** Same charmap infrastructure.
- **Integration role:** Historical compatibility for older FR1 datasets.
- **Risks:** Very small byte-level deltas from later FR variant can silently misdecode accents/symbols.
- **Study notes:** Treat as separate codec in migration scripts; don’t collapse with FR69 automatically.

## `NS_4551-1`
- **Purpose:** Norwegian ISO646 variant (`ISO646-NO`, `NO`, `ISO-IR-60`).
- **Important symbols/configuration:** `0x5B-0x5D` = `Æ Ø Å`; lowercase at `0x7B-0x7D`; `0x7E` is overline.
- **Dependencies:** Standard glibc charmap handling.
- **Integration role:** Legacy NO encoding path for conversion/locales.
- **Risks:** Bracket bytes remapped to Nordic letters; overline at `0x7E` differs from common tilde expectation.
- **Study notes:** Compare with `NS_4551-2` for alternative national replacement choices.

## `NS_4551-2`
- **Purpose:** Alternate Norwegian ISO646 variant (`NO2`, `ISO646-NO2`, `ISO-IR-61`).
- **Important symbols/configuration:** `0x23` is section sign (not `#`); `0x5B-0x5D` still `Æ Ø Å`; `0x7E` is vertical line.
- **Dependencies:** glibc charmap + ECMA profile.
- **Integration role:** Supports second Norwegian national variant in conversion tables.
- **Risks:** Looks close to `NS_4551-1` but differs in key punctuation slots (`0x23`, `0x7E`).
- **Study notes:** Essential to identify exact source variant before bulk transcoding archives.

## `PT`
- **Purpose:** Portuguese ISO646 variant (`ISO646-PT`, `ISO-IR-16`).
- **Important symbols/configuration:** `0x40` section sign; `0x5B/0x5C/0x5D` = `Ã Ç Õ`; lowercase at `0x7B/0x7C/0x7D`; `0x7E` degree sign.
- **Dependencies:** ECMA registry mapping in glibc format.
- **Integration role:** Legacy Portuguese 7-bit interchange support.
- **Risks:** National replacements at punctuation positions can break parsers expecting ASCII delimiters.
- **Study notes:** Pair with `PT2` when auditing Portuguese legacy data sources.

## `PT154`
- **Purpose:** 8-bit Cyrillic Asian encoding (alias `Cyrillic-Asian`) with ASCII lower half and rich Cyrillic upper half.
- **Important symbols/configuration:** `0x80-0xFF` includes many non-Russian Cyrillic letters (Kazakh/Bashkir/etc.), punctuation, and symbols.
- **Dependencies:** IANA-sourced mapping interpreted by glibc charmap loader.
- **Integration role:** Regional Cyrillic interoperability for Central Asian text.
- **Risks:** Easily confused with CP1251-like code pages but not byte-identical in extended region.
- **Study notes:** Validate target-script letters (e.g., descender/stroke variants) before claiming compatibility with “Windows Cyrillic”.

## `PT2`
- **Purpose:** Second Portuguese ISO646 variant (`ISO646-PT2`, `ISO-IR-84`).
- **Important symbols/configuration:** Similar to `PT` but `0x40` is acute accent and `0x7E` is tilde (instead of section/degree).
- **Dependencies:** Same ECMA/glibc charmap pipeline.
- **Integration role:** Alternative legacy Portuguese mapping option.
- **Risks:** Close resemblance to `PT` invites accidental misselection and subtle accent corruption.
- **Study notes:** Best handled as distinct codec in detection heuristics.

## `RK1048`
- **Purpose:** Kazakh-oriented Cyrillic single-byte encoding (`STRK1048-2002` alias).
- **Important symbols/configuration:** ASCII base + extended Cyrillic and symbols; includes Euro at `0x88`; one explicitly undefined slot at `0x98`.
- **Dependencies:** Unicode 3.2-based mapping and glibc charmap parser.
- **Integration role:** Historic Kazakh text conversion path (often compared against CP1251 derivatives).
- **Risks:** Undefined byte (`0x98`) and near-CP1251 similarity can produce non-roundtrippable conversions.
- **Study notes:** In tests, include undefined-byte behavior and mixed Cyrillic punctuation scenarios.

## `SAMI`
- **Purpose:** Latin-Lappish/Sami encoding (`ISO-IR-158`, aliases `LAP`, `LATIN-LAP`).
- **Important symbols/configuration:** Includes full C1 controls at `0x80-0x9F`; upper range mainly Sami/extended Latin letters (`U+01xx` block, eng, ezh variants).
- **Dependencies:** glibc charmap + ECMA registry definitions.
- **Integration role:** Legacy Sami-language support where standard Latin-1 was insufficient.
- **Risks:** C1 control occupancy and sparse non-Latin-1 upper mapping can surprise renderers and normalization tools.
- **Study notes:** Distinguish from `SAMI-WS2`, which is CP1252-based and much more punctuation-rich.

## `SAMI-WS2`
- **Purpose:** Windows Sami codepage variant (`WS2`, `WINDOWS-SAMI2`), explicitly CP1252-based.
- **Important symbols/configuration:** Keeps CP1252 punctuation framework and injects Sami letters (`ENG`, `EZH`, caron/stroke forms, etc.) in extended slots.
- **Dependencies:** External historical source URLs noted in comments; consumed by glibc charmap loader.
- **Integration role:** Practical compatibility with historical Windows Sami documents.
- **Risks:** Nonstandard/custom distribution; may differ from assumptions about official Microsoft code pages.
- **Study notes:** Prefer this map over `SAMI` when source data provenance is Windows desktop tooling.

## `SEN_850200_B`
- **Purpose:** Finnish/Swedish ISO646 profile (`FI`, `SE`, `ISO646-FI`, `ISO646-SE`, `ISO-IR-10`).
- **Important symbols/configuration:** `0x24` currency sign; `0x5B-0x5D` = `Ä Ö Å`; lowercase at `0x7B-0x7D`; `0x7E` overline.
- **Dependencies:** ECMA registry + glibc charmap handling.
- **Integration role:** Shared Nordic legacy mapping baseline.
- **Risks:** Shared aliases across FI/SE contexts can hide country-specific expectations in archives.
- **Study notes:** Structurally close to Norwegian variants; verify `0x7E` semantics during conversions.

## `SEN_850200_C`
- **Purpose:** Swedish second variant (`SE2`, `ISO646-SE2`, `ISO-IR-11`).
- **Important symbols/configuration:** Distinctive `É/é` at `0x40/0x60`; `Ü/ü` at `0x5E/0x7E`; still has `Ä Ö Å` at `0x5B-0x5D`.
- **Dependencies:** glibc charmap parser and ECMA mapping metadata.
- **Integration role:** Alternate Swedish legacy encoding for datasets needing extra acute/umlaut coverage.
- **Risks:** High collision risk with other Nordic ISO646 variants because only a few bytes differ.
- **Study notes:** Build byte-level diff tables against `SEN_850200_B` for robust auto-detection.

