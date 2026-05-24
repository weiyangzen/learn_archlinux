# Research: sources/base-system/glibc/localedata/charmaps/VIDEOTEX-SUPPL

Source group: `group-002383-caa14806e299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/localedata/charmaps/T.61-8BIT`

- **Purpose**: Defines glibc charmap for ECMA/ISO-IR-103 (T.61) legacy 8-bit text, including ASCII/C1 controls and many Latin extended letters.
- **Important symbols/config**: `code_set_name T.61-8BIT`; aliases `T.61`, `ISO-IR-103`; many dead-key style entries via pseudo symbols like `<UE002>`..`<UE00F>` mapped to lead bytes `0xC1`..`0xCF`.
- **Encoding structure**: Mixes single-byte mappings and two-byte composed sequences (e.g., `/xc2/x41` for Á). Also remaps some ASCII punctuation to upper half (`$` at `0xA4`, `#` at `0xA6`).
- **Dependencies**: Relies on glibc charmap parser semantics for multi-byte byte sequences and Unicode symbolic names `<Uxxxx>`.
- **Integration role**: Input to `localedef`/locale generation and iconv-style conversion paths for old T.61 data interoperability.
- **Risks**: Pseudo non-characters (`<UE...>`) and composition bytes can make round-trip behavior fragile; displaced punctuation and variable-length behavior can break software assuming plain ASCII compatibility.

## FILE: `sources/base-system/glibc/localedata/charmaps/TCVN5712-1`

- **Purpose**: Vietnamese legacy encoding (TCVN 5712-1:1993) charmap with rich precomposed and combining-tone support.
- **Important symbols/config**: `mb_cur_min 1`, `mb_cur_max 2`; aliases `TCVN`, `TCVN-5712`, `TCVN5712-1:1993`.
- **Encoding structure**: Large single-byte Vietnamese block (`0x80`-`0xFF`), explicit combining marks (`0xB0`-`0xB4`), plus 2-byte compositions (e.g., base Latin + tone byte like `/x43/xb3`).
- **Notable quirk**: Several C0 control-byte values are reassigned to letters (e.g., `0x01`, `0x02`, `0x04`...), so this is not control-safe ASCII in the low range.
- **Dependencies**: Depends on glibc multi-byte charmap handling and normalization-sensitive Unicode mappings.
- **Integration role / risks**: Critical for decoding historical Vietnamese text, but control-byte reuse and mixed precomposed+combining strategy can cause protocol breakage, text sanitation issues, and nontrivial round-trip edge cases.

## FILE: `sources/base-system/glibc/localedata/charmaps/TIS-620`

- **Purpose**: Thai national standard single-byte charset definition (TIS-620 family aliases).
- **Important symbols/config**: Aliases include `TIS620`, `TIS620-0`, `TIS620.2529-1`, `TIS620.2533-0`, `ISO-IR-166`.
- **Encoding structure**: `0x00-0x7F` is ASCII-like; Thai letters/signs/digits occupy `0xA1-0xFB`.
- **Width behavior**: Includes `WIDTH` section marking Thai combining marks (e.g., `U+0E31`, `U+0E34..U+0E3A`, `U+0E47..U+0E4E`) as zero-width.
- **Dependencies**: Requires consumers honoring both CHARMAP and WIDTH metadata for terminal/layout correctness.
- **Integration role / risks**: Core legacy Thai interoperability charset; if WIDTH is ignored, rendering/cursor movement breaks; undefined gaps in upper-byte range can expose fallback/validation bugs.

## FILE: `sources/base-system/glibc/localedata/charmaps/TSCII`

- **Purpose**: Tamil Standard Code for Information Interchange (TSCII v1.7-based) charmap.
- **Important symbols/config**: Declares `mb_cur_min 1`, `mb_cur_max 1`, but contains many multi-byte output sequences for Tamil glyph forms.
- **Encoding structure**: Beyond base bytes, maps Unicode sequences to 2- and 3-byte patterns (e.g., vowel-sign + consonant compositions), reflecting glyph-oriented legacy behavior.
- **Special markers**: Contains `%IRREVERSIBLE%` on one mapping (`<U0B87> /xad`) and another direct `<U0B87> /xfe`, signaling non-bijective conversion concerns.
- **Dependencies**: Depends heavily on converter logic that can interpret contextual Tamil sequence mappings, not just 1:1 code points.
- **Integration role / risks**: Enables compatibility with historical Tamil data streams; high risk of ambiguity, irreversibility, and shaping/normalization mismatches in modern Unicode pipelines.

## FILE: `sources/base-system/glibc/localedata/charmaps/VIDEOTEX-SUPPL`

- **Purpose**: Supplementary Videotex/ISO-IR-70 style 8-bit set with Latin extensions, symbols, arrows, fractions, and accent-composition leads.
- **Important symbols/config**: Alias `ISO-IR-70`; includes C0+C1 controls, punctuation, directional arrows, typographic quotes, music note, and fractional eighths.
- **Encoding structure**: Similar dead-key composition model to T.61 (`<UE00x>` lead bytes with following base letters), plus single-byte extra symbols.
- **Notable quirk**: Uses `U+203E OVERLINE` at `0x7E` instead of ASCII tilde in primary mapping (tilde appears via composed entry).
- **Dependencies**: Requires glibc charmap multi-byte sequence handling and compatibility with ECMA registry naming.
- **Integration role / risks**: Useful for legacy videotex/document interchange; risk of display mismatch and lossy conversion where consumers expect strict ASCII semantics.

## FILE: `sources/base-system/glibc/localedata/charmaps/VISCII`

- **Purpose**: Legacy Vietnamese 8-bit encoding (VISCII) with dense precomposed Vietnamese letters.
- **Important symbols/config**: No explicit `mb_cur_*` declarations; mapping is effectively single-byte plus heavy reassignment in control/upper ranges.
- **Encoding structure**: ASCII printable range kept; many Vietnamese letters mapped across `0x80-0xFF`; several C0 positions repurposed to printable Vietnamese characters.
- **Dependencies**: Depends on Unicode precomposed repertoire coverage and charmap consumers tolerating nonstandard control-byte assignments.
- **Integration role**: Supports import/export of historical Vietnamese data predating UTF-8 ubiquity.
- **Risks / study notes**: Control-character collisions can corrupt binary/protocol text paths; compare with `TCVN5712-1` to understand two different Vietnamese legacy strategies (precomposed-heavy single-byte vs mixed composition).

