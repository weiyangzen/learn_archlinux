# Research: sources/base-system/glibc/localedata/charmaps/ISO_6937-2-ADD

Source group: `group-002379-7c431504662b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO-IR-209`
- **Purpose:** Single-byte proposed Sami charset (`ISO-IR-209`) mapping bytes to Unicode, including extended Sami/Latin letters.
- **Important symbols/config:** `<code_set_name> ISO-IR-209`, `% source` points to ISO-IR/209 PDF, `% comment` says “Proposed sami charset”; extended region includes `ENG` (`U014A/U014B`), `EZH`, caron/stroke variants.
- **Dependencies:** glibc charmap grammar (`<comment_char>`, `<escape_char>`, `CHARMAP`/`END CHARMAP`) and Unicode code point naming.
- **Integration role:** Used by locale/iconv tooling when this legacy encoding is selected; bridges old byte data to Unicode.
- **Risks/study notes:** It is explicitly “proposed” (not broadly deployed), has sparse/legacy punctuation in `0x80-0x9F`, and includes private-style legacy repertoire choices that may not round-trip with modern datasets.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO-IR-90`
- **Purpose:** `ISO-IR-90` (`ISO_6937-2:1983`) charmap with both single-byte and accent-composition mappings.
- **Important symbols/config:** Alias `ISO_6937-2:1983`; uses pseudo symbols like `<UE002> ... (not a real character)` for non-spacing accents and many 2-byte sequences such as `/xc2/x41 -> U00C1`.
- **Dependencies:** Requires charmap parser support for multibyte sequences and combining-lead semantics encoded as pseudo code points.
- **Integration role:** Enables conversion for legacy teletext/broadcast/document text encoded with ISO 6937-2 rules.
- **Risks/study notes:** Lead-byte accents can be ambiguous if consumed alone; pseudo `UE00x` entries are implementation artifacts, not real Unicode characters.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_10367-BOX`
- **Purpose:** Box-drawing/screen-graphics set (`ISO-IR-155`) for terminal-style line art.
- **Important symbols/config:** Alias `ISO-IR-155`; `0xC0-0xDD` map to box drawing, block, and shade characters; includes `<UE019>` “Unit space B”.
- **Dependencies:** Standard charmap format and Unicode box/block code points.
- **Integration role:** Supports conversion of old UI/text-art encodings to Unicode terminals.
- **Risks/study notes:** Graphic intent can degrade under fonts lacking these glyphs; `<UE019>` is a compatibility placeholder rather than normal text semantics.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_10646`
- **Purpose:** Large mnemonic charmap for ISO/IEC 10646 (Unicode UCS plane subset) with many aliases/synonyms.
- **Important symbols/config:** `<mb_cur_max> 2`; header says only part of 10646 is tabled; extensive mnemonic names (`<A>`, `<A'>`, etc.), duplicate aliases, compatibility/pseudo symbols near `xE0/x00..`.
- **Dependencies:** Multibyte parsing, mnemonic symbol-name conventions, broad Unicode repertoire.
- **Integration role:** Core “symbolic name to Unicode code unit sequence” bridge used by locale tooling/tests requiring mnemonic char names.
- **Risks/study notes:** Very large and heterogeneous table; duplicate aliases and compatibility symbols can confuse tooling if strict uniqueness/round-trip assumptions are made.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_11548-1`
- **Purpose:** Braille encoding (`ISO/TR 11548-1`) mapping all 256 byte values to Unicode Braille patterns `U2800..U28FF`.
- **Important symbols/config:** Strict 1:1 progression from `/x00` to `/xff`; `WIDTH` section sets `<U2800>...<U28FF> 1`.
- **Dependencies:** Unicode Braille block and width handling in locale data.
- **Integration role:** Enables deterministic byte/Braille conversions and terminal display width behavior.
- **Risks/study notes:** Width is forced to 1; rendering quality still depends on font support and assistive stack behavior.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_2033-1983`
- **Purpose:** E13B/MICR-related minimal repertoire (`ISO-IR-98`) for check-processing symbols.
- **Important symbols/config:** Aliases `ISO-IR-98`, `E13B`; mostly controls, digits `0-9`, and OCR symbols `U2446..U2449`.
- **Dependencies:** Standard charmap parser and OCR symbol Unicode points.
- **Integration role:** Niche legacy financial data interchange compatibility.
- **Risks/study notes:** Very limited character set; unsuitable for general text and easy to misuse as a normal single-byte encoding.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_5427`
- **Purpose:** KOI-7 (`ISO-IR-37`) Cyrillic 7-bit mapping.
- **Important symbols/config:** Aliases `KOI-7`; ASCII control/number/punctuation retained, while `0x40-0x7E` map to Cyrillic letters (lower and upper).
- **Dependencies:** 7-bit transport assumptions and Unicode Cyrillic mapping.
- **Integration role:** Supports historical Soviet/Russian text decoding.
- **Risks/study notes:** Not ASCII-compatible in letter range; mixed-language text can be mis-decoded if charset detection is wrong.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_5427-EXT`
- **Purpose:** Extension set (`ISO-IR-54`) complementing KOI-7 with additional Cyrillic letters/historic forms.
- **Important symbols/config:** Alias `ISO_5427:1981`; maps supplemental Cyrillic (e.g., DJE/GJE/IO/YAT/FITA/IZHITSA) into `0x40..0x73`.
- **Dependencies:** Intended to pair conceptually with base KOI-7 repertoire.
- **Integration role:** Adds orthographic coverage needed by broader Cyrillic traditions beyond base KOI-7.
- **Risks/study notes:** Alone it is incomplete for full text; must be interpreted as extension context, otherwise byte semantics are ambiguous.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_5428`
- **Purpose:** Greek 7-bit set (`ISO-IR-55`) including classical letters and diacritic helper symbols.
- **Important symbols/config:** Includes pseudo non-spacing entries `UE012/UE013/UE014`; maps Greek capitals/smalls and historical letters (stigma, digamma, koppa, sampi).
- **Dependencies:** Legacy composition behavior externalized via pseudo entries.
- **Integration role:** Historical/philological Greek text support in legacy encodings.
- **Risks/study notes:** Combining/diacritic behavior is not native Unicode combining here; conversion pipelines must interpret pseudo markers carefully.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_646.BASIC`
- **Purpose:** Minimal ISO 646 basic reference repertoire (`REF`) for restricted interchange.
- **Important symbols/config:** Alias `ISO_646.BASIC:1983`; contains only `NUL`, selected punctuation, digits, A-Z/a-z, underscore, and space.
- **Dependencies:** None beyond standard charmap parser.
- **Integration role:** Baseline portable subset for tests or constrained protocols.
- **Risks/study notes:** Extremely incomplete (missing many controls/symbols); wrong choice for general text processing.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_646.IRV`
- **Purpose:** Full 7-bit International Reference Version of ISO 646.
- **Important symbols/config:** Aliases `ISO-IR-2`, `IRV`; includes full C0 controls, printable ASCII-like set, `0x24` as `CURRENCY SIGN` and `0x7E` as `OVERLINE`.
- **Dependencies:** ISO 646 national-variant framework.
- **Integration role:** Canonical baseline for many national variants and historical interchange.
- **Risks/study notes:** Differs from modern ASCII at key points (`$`, `~`), so naive ASCII assumptions can corrupt data.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_6937`
- **Purpose:** Main ISO 6937:1992 multibyte Latin encoding (`ISO6937`) with combining accent lead bytes.
- **Important symbols/config:** Uses many pseudo non-spacing entries (`UE002` etc.) plus composed two-byte mappings (`/xcN/xYY`); broad Latin extensions and symbols.
- **Dependencies:** Requires multibyte parsing and lead-byte composition rules.
- **Integration role:** Major legacy broadcast/teletext/document charset conversion path.
- **Risks/study notes:** Incorrect handling of accent lead bytes breaks round-trip; pseudo entries are internal artifacts, not output characters.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_6937-2-25`
- **Purpose:** `ISO-IR-152` variant/subset of 6937-2 with selected supplemental characters.
- **Important symbols/config:** Keeps full control range and sparse high-byte assignments (arrows, quotes, ligatures, musical/fraction symbols, W/Y-circumflex family) without large composing tables.
- **Dependencies:** Same charmap grammar as 6937 family; simpler than full 6937 composition.
- **Integration role:** Compatibility for specific profile implementations using limited ISO-6937 supplements.
- **Risks/study notes:** Sparse upper-half means many expected Latin extensions are absent; profile confusion with full ISO_6937 is likely.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_6937-2-ADD`
- **Purpose:** Additional set (`ISO-IR-142`) tied to ISO 6937-2:1983, effectively a rich supplement with composition mappings.
- **Important symbols/config:** Similar structure to full 6937 with pseudo non-spacing markers and two-byte accent compositions; includes symbols like arrows, fractions, ligatures.
- **Dependencies:** Multibyte composition semantics and compatibility with 6937 ecosystem.
- **Integration role:** Extends base 6937-2 deployments needing wider Latin/script coverage.
- **Risks/study notes:** High overlap with `ISO_6937` can hide subtle differences; conversion tables must match exact profile name.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_8859-1,GL`
- **Purpose:** Custom/test-oriented ISO-8859-1-style charmap with alternative symbolic names for collation testing.
- **Important symbols/config:** Uses `\dNNN` decimal escapes (not `/xNN`), extensive synonyms (`<A>`, `<alert>`, etc.), comments explicitly describe it as test/collation work.
- **Dependencies:** Parser must accept this legacy naming/escape style; tied to test collation definitions.
- **Integration role:** Research/test artifact for symbol naming and collation behavior, not a clean production charset definition.
- **Risks/study notes:** Contains spelling inconsistencies/typos and nonstandard naming; should not be treated as authoritative ISO-8859-1 mapping source.

## FILE: `sources/base-system/glibc/localedata/charmaps/ISO_8859-SUPP`
- **Purpose:** Supplementary Latin set (`ISO-IR-154`, `LATIN1-2-5`) combining extra letters/symbols beyond base Latin-1.
- **Important symbols/config:** Standard C0/C1 + printable ASCII base; high bytes map to mixed Latin extensions (macron/ogonek/circumflex families, ligatures, thorn/eth, arrows, fractions).
- **Dependencies:** Unicode Latin Extended blocks and legacy ISO profile compatibility.
- **Integration role:** Provides interoperability for texts requiring characters across multiple Latin national repertoires.
- **Risks/study notes:** Hybrid nature can be mistaken for a single national encoding; charset labeling precision is important.

## FILE: `sources/base-system/glibc/localedata/charmaps/IT`
- **Purpose:** Italian national ISO 646 variant (`ISO-IR-15`, `ISO646-IT`).
- **Important symbols/config:** Replaces several ASCII positions with Italian-needed symbols/letters (e.g., `0x23 -> £`, `0x40 -> §`, `0x5B/0x5C/0x5D -> °/ç/é`, `0x60/0x7B..0x7E -> ù/à/ò/è/ì`).
- **Dependencies:** ISO 646 national replacement model.
- **Integration role:** Legacy Italian text compatibility where 7-bit national variants were used.
- **Risks/study notes:** Strongly non-ASCII at replaced code points; software assuming US-ASCII punctuation will misinterpret text.

