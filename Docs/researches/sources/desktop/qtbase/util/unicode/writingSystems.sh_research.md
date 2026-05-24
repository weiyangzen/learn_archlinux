# Research: sources/desktop/qtbase/util/unicode/writingSystems.sh

Source group: `group-017493-5b001c126e2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/unicode/.gitattributes`
**Purpose**
- Forces `data/*.txt` to be stored/checked out without CRLF normalization (`-crlf`).

**Important config**
- Single attribute rule: `data/*.txt -crlf`.

**Dependencies**
- Relies on Git attribute handling.

**Integration role**
- Protects Unicode source data files from line-ending conversion that could break parsers/diffs in the generator pipeline.

**Risks**
- If bypassed or overridden globally, subtle parsing or reproducibility issues can appear in generated tables.

**Study notes**
- Treat these data files as canonical byte-oriented inputs, not “text to normalize”.

---

## `sources/desktop/qtbase/util/unicode/README`
**Purpose**
- Operational runbook for updating Qt’s Unicode data generation inputs and handling required source/API follow-ups.

**Important symbols/configuration**
- Update entrypoint: `./update_ucd.sh $Version`.
- Version coupling points: `QChar::UnicodeVersion`, `initAgeMap`, `DATA_VERSION_S*`.
- Output target emphasis: `src/corelib/text/qunicodetables.cpp`.
- Additional files: IDNA mapping/test files, `qt_attribution.json`, boundary-finder test data.

**Dependencies**
- Unicode UCD/IDNA upstream files.
- Qt enums and related consumers (`qchar.h`, `qharfbuzzng.cpp`, `qfontconfigdatabase.cpp`).
- Build + test workflow (`tst_QTextBoundaryFinder` called out explicitly).

**Integration role**
- Documents cross-module contract when Unicode versions add new properties/scripts/classes and when public API docs must be updated.

**Risks**
- Missing enum/map updates can cause `qFatal()` stops in generator.
- Public API enum additions require doc sync.
- Attribution/version metadata can drift from real UCD revision.

**Study notes**
- This file is the authoritative checklist for upgrades; follow in order before trusting regenerated outputs.

---

## `sources/desktop/qtbase/util/unicode/main.cpp`
**Purpose**
- Unicode table generator tool for Qt Core text internals; reads UCD-derived text files and emits `qunicodetables.cpp` and `qunicodetables_p.h`.

**Important symbols/configuration**
- Version constants: `DATA_VERSION_S "17.0"`, `DATA_VERSION_STR "QChar::Unicode_17_0"`.
- Hard requirement: Qt `>= 6.9` (`#error` guard).
- Core property model: `PropertyFlags`, serialized `Properties` bitfields (target size 16 bytes).
- Global maps/init functions for UCD properties: category, direction, script, age, line/word/sentence/grapheme breaks, East Asian width, IDNA, emoji flags.
- Central data store: `UnicodeData` (one entry per code point up to `QChar::LastValidCodePoint`).
- Input readers: `readUnicodeData()`, `readDerivedAge()`, `readScripts()`, `readIdnaMappingTable()`, etc.
- Output builders/compressors: `createPropertyInfo()`, `createCompositionInfo()`, `createLigatureInfo()`, `createSpecialCaseMap()`, `createNormalizationCorrections()`, `createIdnaMapping()`.

**Dependencies**
- QtCore and Qt private APIs (`qspan`, `qstringiterator_p`, `qxpfunctional`, etc.).
- Local `data/*.txt` Unicode files plus IDNA files.
- Writes into `../../src/corelib/text/` generated sources.

**Integration role**
- Produces runtime lookup tables/functions used by Qt text, normalization, boundary analysis, script detection, and URL IDNA processing.
- Encodes invariants that downstream code assumes (bit widths, surrogate-related assumptions, specific class mappings).

**Risks**
- Many hardcoded assumptions can break on future Unicode changes:
- Unhandled new enum/property values trigger `qFatal()`.
- Bitfield size limits (`case diff`, `unicodeVersion`, break classes, etc.) may overflow with future expansion.
- Some behavior is intentionally tailored/divergent (e.g., IDNA underscore allowance, word-break remapping for `.` and `:`).
- Several assertions assume surrogate-related constraints for casing/mirroring/ligatures.
- Large eager initialization (`0..0x10FFFF`) is heavy but intentional for offline generation.

**Study notes**
- `main()` order matters: map init -> data reads -> status resolution -> dedup/compression -> file emission.
- `README` and this file are tightly coupled; upgrade failures are expected signals to extend enums/maps/consumers.

---

## `sources/desktop/qtbase/util/unicode/unicode.pro`
**Purpose**
- qmake project file for building the Unicode generator utility.

**Important symbols/configuration**
- `SOURCES += main.cpp`
- `QT = core core-private`
- `CONFIG += console`
- `DEFINES += QT_FORCE_ASSERTS`

**Dependencies**
- Qt Core + private module headers/APIs.

**Integration role**
- Enables local build of the generator executable used during Unicode data refreshes.

**Risks**
- Private API dependency increases sensitivity to Qt version/toolchain changes (consistent with `main.cpp`’s explicit version gate).

**Study notes**
- Forced asserts are intentional to catch data/model invariants during generation.

---

## `sources/desktop/qtbase/util/unicode/update_ucd.sh`
**Purpose**
- Automates download and replacement of Unicode/IDNA data files used by Qt Unicode tooling and tests.

**Important symbols/configuration**
- Usage: `./update_ucd.sh <UNICODE-VERSION>`.
- Downloads:
- `.../$VERSION/ucd/UCD.zip`
- `.../$VERSION/idna/IdnaMappingTable.txt`
- `.../$VERSION/idna/IdnaTestV2.txt`
- Target dirs include generator data and test datasets under `tests/auto/...`.

**Dependencies**
- External tools: `realpath`, `mktemp`, `wget`, `unzip`, `find`, `grep`, `cp`.
- Network access to `unicode.org`.

**Integration role**
- Keeps source data and test fixtures aligned before regenerating tables with `main.cpp`.

**Risks**
- `tmp=$(mktemp)` followed by `wget -P "$tmp"` assumes directory semantics; portability depends on platform behavior.
- `find ... -name '*.txt' -o -name '*.html'` precedence can overmatch if not grouped.
- Matching by basename only (`find "$tmp" -name "$base_name" -print -quit`) can be ambiguous if duplicates exist.

**Study notes**
- Script updates files only; it does not run the generator/build/tests. README’s remaining manual steps are still required.

---

## `sources/desktop/qtbase/util/unicode/writingSystems.sh`
**Purpose**
- Legacy helper script to derive a `writingSystems` list (historically for `QFontDatabase::WritingSystem` guidance) from `data/Scripts.txt`.

**Important symbols/configuration**
- Pipeline uses `grep | awk | grep -Ev | sed | uniq`.
- Hardcoded transformations/removals for scripts and East Asian remapping names.
- Appends `Other` terminal entry.

**Dependencies**
- POSIX shell tools and `data/Scripts.txt`.

**Integration role**
- Ancillary utility; not part of the core `main.cpp` generation path.

**Risks**
- Logic is explicitly based on old Unicode-era assumptions and heavy hardcoded filtering.
- Output freshness/semantic correctness is questionable for modern Unicode releases.

**Study notes**
- README already flags this as likely stale and needing further research before trusting for enum updates.

