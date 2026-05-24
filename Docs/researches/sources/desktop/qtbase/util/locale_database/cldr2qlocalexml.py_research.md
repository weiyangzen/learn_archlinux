# Research: sources/desktop/qtbase/util/locale_database/cldr2qlocalexml.py

Source group: `group-017485-da830614c430`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/locale_database/README`
- **Purpose:** Top-level operator note for the CLDR → Qt locale-data generation pipeline.
- **Important symbols/config:** Points to `cldr2qlocalexml.py` (extract CLDR to XML), `qlocalexml2cpp.py` (emit C++ tables), plus `enumdata.py`/`zonedata.py` maintenance; recommends `PYTHONUTF8=1` on Windows.
- **Dependencies:** CLDR archive/tree and downstream Qt corelib generated headers.
- **Integration role:** Human-run workflow glue; defines update sequence and touched outputs.
- **Risks:** Explicitly warns commit-time verification may fail for generated data (`--no-verify`), so reviewer discipline is required.
- **Study notes:** Read first before any CLDR version bump; it encodes expected regeneration behavior and file impact.

### `sources/desktop/qtbase/util/locale_database/cldr.py`
- **Purpose:** Main CLDR ingestion layer; `CldrReader` orchestrates extraction, `CldrAccess` handles low-level XML/locale/supplement access.
- **Important symbols/config:** `likelySubTags()`, `zoneData()`, `readLocales()`, `codesToIdName()`, `bcp47Aliases()`, `readWindowsTimeZones()`, `readMetaZoneMap()`, `cldrVersion`.
- **Dependencies:** `ldml` scanners (`Node`, `XmlScanner`, `Supplement`, `LocaleScanner`), `enumdata`, `zonedata`, `qlocalexml.Locale`, standard `minidom`, `datetime`.
- **Integration role:** Core data source for `cldr2qlocalexml.py`; produces normalized locale and timezone structures consumed by `QLocaleXmlWriter`.
- **Risks:** Heavy reliance on `assert` for data invariants; strict metazone version check (`2018e`) may break on CLDR format change; singleton-style mutable default caches assume one root per process.
- **Study notes:** Pay attention to locale fallback/inheritance chain, alias normalization (CLDR ID → IANA), and unknown-code handling paths for enum updates.

### `sources/desktop/qtbase/util/locale_database/cldr2qlocalexml.py`
- **Purpose:** CLI entrypoint that converts CLDR input tree into Qt’s intermediate `QLocaleXML`.
- **Important symbols/config:** Args: `cldr_path`, optional `out_file`, `--calendars` (`gregorian/persian/islamic`), `-v/-q`; validates `common/main/root.xml`.
- **Dependencies:** `CldrReader` (`cldr.py`) and `QLocaleXmlWriter` (`qlocalexml.py`).
- **Integration role:** First executable stage in the regeneration pipeline before C++ table generation.
- **Risks:** CLDR format drift beyond versions it mentions may require script adaptation; output path validation is strict (`.xml`).
- **Study notes:** Trace execution order: enum tables → likely subtags → zone data → locales; this order matches XML schema expectations.

### `sources/desktop/qtbase/util/locale_database/dateconverter.py`
- **Purpose:** Converts CLDR/LDML date-time pattern tokens to Qt format tokens.
- **Important symbols/config:** `Converter.convert()` token scanner; per-letter handlers (`a`, `c`, `L`, `S`, `x`, `y`, `Z`, etc.); `convert_date()` convenience wrapper.
- **Dependencies:** Used by `ldml.LocaleScanner.textPatternData()`.
- **Integration role:** Normalizes locale date/time format strings before serialization to QLocaleXML.
- **Risks:** Unsupported CLDR tokens are dropped (with separator trimming), which can lose fidelity; behavior must stay in sync with `qlocale_mac.mm`.
- **Study notes:** For format bugs, inspect specific token handlers first; the conversion policy is intentionally lossy where Qt lacks equivalent semantics.

### `sources/desktop/qtbase/util/locale_database/enumdata.py`
- **Purpose:** Canonical enum backing data (language/territory/script maps + aliases) tied to public Qt API stability.
- **Important symbols/config:** `language_map`, `territory_map`, `script_map`, and corresponding `*_aliases`; strong append-only guidance between major versions.
- **Dependencies:** Consumed by `cldr.py`, `qlocalexml.py`, and generation scripts.
- **Integration role:** Bridges CLDR codes/names to stable Qt enum IDs used in generated data and runtime APIs.
- **Risks:** Reordering or mid-cycle renumbering is ABI/API breaking; adding low-quality/draft-only CLDR entries can create dead enum surface.
- **Study notes:** Unknown-code warnings from generator runs are the trigger to consider updates; aliases preserve source compatibility across renames.

### `sources/desktop/qtbase/util/locale_database/formattags.txt`
- **Purpose:** Compact reference list of Qt-supported date/time format tags.
- **Important symbols/config:** Enumerates day/month/year/hour/min/sec/ms/am-pm/timezone tokens and semantics.
- **Dependencies:** Informational companion for date conversion logic.
- **Integration role:** Developer reference during format-mapping maintenance/debugging.
- **Risks:** Can drift from actual parser behavior if not maintained with code.
- **Study notes:** Useful quick cross-check when reviewing `dateconverter.py` token choices.

### `sources/desktop/qtbase/util/locale_database/iso639_3.py`
- **Purpose:** Loads ISO-639 code tables and provides normalized lookup entries.
- **Important symbols/config:** `LanguageCodeEntry` (`id()`, custom `__repr__`), `LanguageCodeData` (`query()`); strict asserts on ASCII and code lengths.
- **Dependencies:** Tab-separated ISO input file; Python `dataclasses` and typing.
- **Integration role:** Shared utility for language-code normalization/lookup in locale tooling.
- **Risks:** Assert-based validation can hard-fail on malformed input; map is keyed by preferred ID (part1 > part2B > part3), so duplicates overwrite.
- **Study notes:** Understand keying policy before relying on reverse/alternate code lookups.

### `sources/desktop/qtbase/util/locale_database/ldml.py`
- **Purpose:** LDML-aware XML scanning layer with locale inheritance, alias path handling, and structured extraction helpers.
- **Important symbols/config:** `Node`, `XmlScanner`, `Supplement`, `LocaleScanner`; `INHERIT='↑↑↑'`; `LocaleScanner.find/__find`, `numericData`, `textPatternData`, `timeZoneNames`.
- **Dependencies:** `xml.dom.minidom`, `localetools.Error`, `dateconverter.convert_date`.
- **Integration role:** Parsing backbone used by `cldr.py` to transform raw CLDR XML into normalized fields.
- **Risks:** Complex inheritance/alias resolution can produce subtle fallback bugs; many invariant checks are `assert`; draft filtering is selective and policy-sensitive.
- **Study notes:** If locale output is wrong, debug `LocaleScanner.__find()` and alias path rewriting (`__xpathJoin`) first.

### `sources/desktop/qtbase/util/locale_database/localetools.py`
- **Purpose:** Shared utility module for errors, version detection, naming normalization, and safe in-place file regeneration.
- **Important symbols/config:** `Error`, `qtVersion`, `names_clash`, `unicode2hex`, `wrap_list`, `AtomicRenameTemporaryFile`, `Transcriber`, `SourceFileEditor`.
- **Dependencies:** `.cmake.conf` for Qt version, filesystem primitives (`Path`, temp files, atomic replace).
- **Integration role:** Common infrastructure used across locale generation and code-update scripts.
- **Risks:** `qtVersion` is resolved at import time (environment-sensitive); transcriber logic depends on exact generated-block markers.
- **Study notes:** `SourceFileEditor` pattern is key for safe partial regeneration of C++ sources.

### `sources/desktop/qtbase/util/locale_database/qlocalexml.py`
- **Purpose:** Defines intermediate locale model and XML read/write pipeline for Qt locale database generation.
- **Important symbols/config:** `Locale`, `QLocaleXmlWriter`, `QLocaleXmlReader`, `Spacer`; writer sections (`enumData`, `likelySubTags`, `zoneData`, `locales`); reader dedupe via `pruneZoneNaming()`.
- **Dependencies:** `enumdata`, `localetools` (`Error`, `qtVersion`), `xml.dom.minidom`, SAX escaping.
- **Integration role:** Central interchange format implementation between CLDR extraction and C++ code emission.
- **Risks:** Reader enforces exact Qt version match; timezone naming structures are complex and partially optional; C-locale overrides are manual and can diverge from CLDR intent.
- **Study notes:** Treat writer/reader as inverse pair; schema and this file must evolve together.

### `sources/desktop/qtbase/util/locale_database/qlocalexml.rnc`
- **Purpose:** Relax NG compact schema for validating QLocaleXML files.
- **Important symbols/config:** Root `localeDatabase` with required ordered groups; `Locale`, timezone structures (`ZoneNames`, `ZoneForms`, `MetaInterval`), numeric/text constraints.
- **Dependencies:** External validator `jing`.
- **Integration role:** Contract for data produced by `QLocaleXmlWriter` and consumed by `QLocaleXmlReader`/downstream generation.
- **Risks:** Comment-level intent can lag implementation details; schema/order mismatches will break validation and pipeline confidence.
- **Study notes:** Use as authoritative structure reference when modifying XML fields or adding calendars/timezone payloads.

