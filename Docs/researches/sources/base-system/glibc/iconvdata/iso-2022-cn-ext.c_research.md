# Research: sources/base-system/glibc/iconvdata/iso-2022-cn-ext.c

Source group: `group-002308-eb5e88139a78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/ibm933.c`
- **Purpose:** Stateful IBM933 (Korean EBCDIC DBCS/SBCS) `<->` UCS-4 converter.
- **Key symbols/config:** `SI`/`SO` shift bytes, `curcs` state (`sb=0`, `db=64`), `EMIT_SHIFT_TO_INIT`, `SAVE_RESET_STATE`, `FROM_LOOP`/`TO_LOOP` via `iconv/loop.c`.
- **Dependencies/integration:** Uses `ibm933.h` mapping tables (`__ibm933sb_to_ucs4`, `__ibm933db_to_ucs4_idx`, reverse tables) and glibc gconv skeleton.
- **Risks:** Stateful transitions can desync on malformed streams; incomplete DBCS pairs and buffer-edge shift emission are critical paths.
- **Study notes:** Pattern matches other IBM93x modules; table quality and gap-index correctness dominate correctness.

### `sources/base-system/glibc/iconvdata/ibm935.c`
- **Purpose:** Stateful IBM935 (Simplified Chinese EBCDIC) `<->` UCS-4 converter.
- **Key symbols/config:** Same state model as IBM933 (`SI`/`SO`, `sb/db`, state in `__count`), 1-byte SBCS and 2-byte DBCS routing.
- **Dependencies/integration:** `ibm935.h` forward/reverse gap tables; glibc loop/skeleton macros.
- **Risks:** Same state machine risks; illegal-byte detection depends on zero/sentinel entries in tables.
- **Study notes:** Near-clone of `ibm933.c` with charset-specific tables.

### `sources/base-system/glibc/iconvdata/ibm937.c`
- **Purpose:** Stateful IBM937 (Traditional Chinese EBCDIC) `<->` UCS-4 converter.
- **Key symbols/config:** `SI`/`SO` state switching, SB/DB mapping via gap tables; `TO` side picks SB first, then DB.
- **Dependencies/integration:** `ibm937.h`, `iconv/loop.c`, `iconv/skeleton.c`.
- **Risks:** Stream-state correctness and handling incomplete double-byte input.
- **Study notes:** Same architecture as IBM933/935; regression tests should emphasize shift toggling and flush behavior.

### `sources/base-system/glibc/iconvdata/ibm939.c`
- **Purpose:** Stateful IBM939 (Japanese Latin/Kanji EBCDIC) `<->` UCS-4 converter.
- **Key symbols/config:** Same SB/DB state engine; special outbound mappings in SBCS path (`U+007E -> 0xA0`, `U+005C -> 0xB2`).
- **Dependencies/integration:** `ibm939.h` tables + standard gconv loop/skeleton machinery.
- **Risks:** Charset-specific remaps can surprise callers expecting strict round-trip with ASCII punctuation.
- **Study notes:** One of the few IBM93x modules with explicit SBCS override logic.

### `sources/base-system/glibc/iconvdata/ibm943.c`
- **Purpose:** IBM943 (Shift-JIS family) `<->` UCS-4 converter, non-SI/SO stateful.
- **Key symbols/config:** Illegal lead-byte filter (`0x80,0xA0,0xFD-0xFF`), single vs double-byte branching, binary search on `__ucs4_to_ibm943db`, special yen/tilde normalization (`0xA5<->0x5C`, `0x203E<->0x7E`).
- **Dependencies/integration:** `ibm943.h` tables, `iconv/loop.c`, `iconv/skeleton.c`.
- **Risks:** Ambiguous yen/backslash and overline/tilde mappings affect round-trip expectations; DB search correctness is table-order dependent.
- **Study notes:** More bespoke than IBM93x; good candidate for targeted unit tests around punctuation and forbidden bytes.

### `sources/base-system/glibc/iconvdata/ibm9448.c`
- **Purpose:** Thin wrapper defining IBM9448 8-bit codec.
- **Key symbols/config:** `TABLES <ibm9448.h>`, `CHARSET_NAME "IBM9448//"`, `HAS_HOLES 0`.
- **Dependencies/integration:** Delegates logic to shared `8bit-gap.c`.
- **Risks:** Behavior entirely table-driven; wrapper itself is low risk.
- **Study notes:** Review `ibm9448.h` for real mapping semantics.

### `sources/base-system/glibc/iconvdata/ibm9448.h`
- **Purpose:** IBM9448 mapping data (to/from UCS-4).
- **Key symbols/config:** `to_ucs4[256]`, `from_idx[]` gap ranges, `from_ucs4[]` reverse map.
- **Dependencies/integration:** Consumed by `8bit-gap.c` template in `ibm9448.c`.
- **Risks:** Duplicate/ambiguous reverse mappings and zero entries in `from_ucs4` can make conversion non-bijective.
- **Study notes:** Mixed Latin/Arabic/Presentation-form coverage; inspect round-trip fidelity for Arabic shaping code points.

### `sources/base-system/glibc/iconvdata/iec_p27-1.c`
- **Purpose:** IEC_P27-1 8-bit codec wrapper.
- **Key symbols/config:** `TABLES <iec_p27-1.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** None in wrapper; table correctness is the core risk.
- **Study notes:** Fully-defined byte space simplifies error behavior.

### `sources/base-system/glibc/iconvdata/inis-8.c`
- **Purpose:** INIS-8 codec wrapper.
- **Key symbols/config:** `TABLES <inis-8.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Undefined byte slots intentionally produce illegal-input behavior.
- **Study notes:** Validate missing-byte handling and fallback strategy in callers.

### `sources/base-system/glibc/iconvdata/inis-cyrillic.c`
- **Purpose:** INIS-CYRILLIC codec wrapper.
- **Key symbols/config:** `TABLES <inis-cyrillic.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Hole handling; legacy data may contain bytes not mapped.
- **Study notes:** Same template behavior as other INIS wrappers.

### `sources/base-system/glibc/iconvdata/inis.c`
- **Purpose:** INIS codec wrapper.
- **Key symbols/config:** `TABLES <inis.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Sparse mapping implies frequent illegal conversions on arbitrary bytes.
- **Study notes:** Pure table module; no custom runtime logic.

### `sources/base-system/glibc/iconvdata/isiri-3342.c`
- **Purpose:** ISIRI-3342 codec wrapper with special NUL semantics.
- **Key symbols/config:** `TABLES <isiri-3342.h>`, `HAS_HOLES 1`, custom `NONNUL(c)` treating `0x80` as mapped-to-U+0000 rather than “hole”.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Unusual `0x80 -> U+0000` can break naïve “zero means unmapped” assumptions.
- **Study notes:** Custom `NONNUL` is the key behavioral override.

### `sources/base-system/glibc/iconvdata/isiri-3342.h`
- **Purpose:** ISIRI-3342 mapping tables.
- **Key symbols/config:** `to_ucs4[256]` with duplicated control ranges and Persian/Arabic letters, `from_idx[]`, `from_ucs4[]`.
- **Dependencies/integration:** Read by `8bit-gap.c` through `isiri-3342.c`.
- **Risks:** Multiple bytes mapping to same UCS values (especially controls/NUL) reduce reversibility.
- **Study notes:** Verify expected bidirectional behavior for Persian digits and punctuation.

### `sources/base-system/glibc/iconvdata/iso-2022-cn-ext.c`
- **Purpose:** Complex stateful ISO-2022-CN-EXT `<->` UCS-4 converter.
- **Key symbols/config:** `ESC/SI/SO/SS2/SS3`, packed `set/ann` bitfields in `__count`, support for GB2312, ISO-IR-165, CNS11643 planes 1-7; unsupported placeholders for GB12345/7589/13131/7590/13132.
- **Dependencies/integration:** `gb2312.h`, `iso-ir-165.h`, `cns11643*.h`, `iconv/loop.c`, `iconv/skeleton.c`.
- **Risks:** Very high state complexity; designation/announcement mismatches, buffer-boundary escape parsing, and unsupported designated sets can trigger errors.
- **Study notes:** Focus on line-level announcement resets and SO/SS2/SS3 transitions when auditing bugs.

### `sources/base-system/glibc/iconvdata/iso-2022-cn.c`
- **Purpose:** ISO-2022-CN `<->` UCS-4 converter (simpler than CN-EXT).
- **Key symbols/config:** `ESC/SI/SO/SS2`, states `ASCII`, `GB2312`, `CNS11643-1/2`; per-line announcement tracking.
- **Dependencies/integration:** `gb2312.h`, `cns11643l1.h`, `cns11643l2.h`, glibc loop/skeleton.
- **Risks:** Faulty inputs without prior designators default behavior may not match strict interpretations.
- **Study notes:** Good baseline to compare with `iso-2022-cn-ext.c` when debugging ext-specific regressions.

### `sources/base-system/glibc/iconvdata/iso-2022-jp-3.c`
- **Purpose:** ISO-2022-JP-3 `<->` UCS-4 converter with JIS X 0213 support and composition handling.
- **Key symbols/config:** Multi-charset state enum, pending output/input packed in `__count`, `EMIT_SHIFT_TO_INIT` flushes buffered chars, composition table (`comp_table_data`) for combining marks.
- **Dependencies/integration:** `jis0201.h`, `jis0208.h`, `jisx0213.h`, loop/skeleton.
- **Risks:** Buffered “lasttwo” handling and combining sequence logic can fail at buffer boundaries; escape-mode switching is intricate.
- **Study notes:** High-value tests: combining marks, plane switches (`ESC $ ( O/P/Q`), partial output flushing.

### `sources/base-system/glibc/iconvdata/iso-2022-jp.c`
- **Purpose:** Unified implementation for ISO-2022-JP and ISO-2022-JP-2 with runtime variant selection.
- **Key symbols/config:** Custom `gconv_init/gconv_end`, direction+variant in `step->__data`, state fields for G0/G2 and optional language-tag parsing (`U+E0000..U+E007F`) in JP-2.
- **Dependencies/integration:** `jis0201/0208/0212`, `gb2312`, `ksc5601`, `iso8859-7jp.h`, loop/skeleton.
- **Risks:** Most complex module here: language-tag driven conversion preference, many escape designations, and multi-charset fallback order.
- **Study notes:** Audit conversion priority (`conversion_lists`) and strictness for non-standard kana usage in JP-2.

### `sources/base-system/glibc/iconvdata/iso-2022-kr.c`
- **Purpose:** ISO-2022-KR `<->` UCS-4 converter with SI/SO switching and initial designator emission.
- **Key symbols/config:** `ESC $ ) C` designator handling, `ASCII_set` vs `KSC5601_set`, `PREPARE_LOOP` emits designator on first external TO invocation.
- **Dependencies/integration:** `ksc5601.h`, loop/skeleton.
- **Risks:** Stateful SI/SO boundaries and first-call designator emission can affect stream concatenation behavior.
- **Study notes:** Verify compatibility with incremental conversion sessions and partial buffers.

### `sources/base-system/glibc/iconvdata/iso-ir-165.h`
- **Purpose:** Inline conversion helpers and table declarations for ISO-IR-165 (CCITT Chinese).
- **Key symbols/config:** `isoir165_to_ucs4`, `ucs4_to_isoir165`, `ISOIR165_FROMSIZE`, `struct gap` reverse indexing.
- **Dependencies/integration:** Used by ISO-2022-CN-EXT module and any converter needing ISO-IR-165 table lookups.
- **Risks:** Strict 94x94 range checks; zero table entries mean unmapped.
- **Study notes:** Core reusable helper; correctness depends on external table arrays.

### `sources/base-system/glibc/iconvdata/iso-ir-197.c`
- **Purpose:** ISO-IR-197 8-bit wrapper.
- **Key symbols/config:** `TABLES <iso-ir-197.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Sparse table behavior.
- **Study notes:** No custom logic.

### `sources/base-system/glibc/iconvdata/iso-ir-209.c`
- **Purpose:** ISO-IR-209 8-bit wrapper.
- **Key symbols/config:** `TABLES <iso-ir-209.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Unmapped-byte handling.
- **Study notes:** Table-driven only.

### `sources/base-system/glibc/iconvdata/iso646.c`
- **Purpose:** Shared converter for many ISO 646 national variants.
- **Key symbols/config:** Runtime variant selection from `names[]`, large switch-based per-codepoint remapping both directions, custom `gconv_init/gconv_end`.
- **Dependencies/integration:** `iconv/loop.c`, `iconv/skeleton.c`; no external mapping tables beyond in-file logic.
- **Risks:** Manual switch matrix is maintenance-heavy and error-prone; asymmetric mappings can produce illegal conversions.
- **Study notes:** This file is policy-heavy; great target for generated-table refactor if behavior parity can be proven.

### `sources/base-system/glibc/iconvdata/iso8859-1.c`
- **Purpose:** ISO-8859-1 `<->` UCS-4 converter.
- **Key symbols/config:** Direct byte<->codepoint mapping; TO side rejects `>0xFF`.
- **Dependencies/integration:** loop/skeleton only.
- **Risks:** Minimal; mostly boundary/error-path behavior.
- **Study notes:** Reference-simple implementation useful for understanding gconv loop macros.

### `sources/base-system/glibc/iconvdata/iso8859-10.c`
- **Purpose:** ISO-8859-10 table-wrapper converter.
- **Key symbols/config:** `TABLES <iso8859-10.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Table correctness only.
- **Study notes:** Fully populated 8-bit map.

### `sources/base-system/glibc/iconvdata/iso8859-11.c`
- **Purpose:** ISO-8859-11 table-wrapper converter.
- **Key symbols/config:** `TABLES <iso8859-11.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Undefined-byte behavior is intentional.
- **Study notes:** Same template pattern as most ISO-8859 variants.

### `sources/base-system/glibc/iconvdata/iso8859-13.c`
- **Purpose:** ISO-8859-13 wrapper.
- **Key symbols/config:** `TABLES <iso8859-13.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Low in wrapper.
- **Study notes:** Fully defined mapping.

### `sources/base-system/glibc/iconvdata/iso8859-14.c`
- **Purpose:** ISO-8859-14 wrapper.
- **Key symbols/config:** `TABLES <iso8859-14.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Table-only.
- **Study notes:** Standard 8-bit gap-template module.

### `sources/base-system/glibc/iconvdata/iso8859-15.c`
- **Purpose:** ISO-8859-15 wrapper.
- **Key symbols/config:** `TABLES <iso8859-15.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Low.
- **Study notes:** Includes Euro-sign era Latin-9 mapping via table.

### `sources/base-system/glibc/iconvdata/iso8859-16.c`
- **Purpose:** ISO-8859-16 wrapper.
- **Key symbols/config:** `TABLES <iso8859-16.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Table-only.
- **Study notes:** Same compact wrapper style.

### `sources/base-system/glibc/iconvdata/iso8859-2.c`
- **Purpose:** ISO-8859-2 wrapper using generic template.
- **Key symbols/config:** Includes `iso8859-2.h` directly; `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-generic.c` (not `8bit-gap.c`).
- **Risks:** Depends on generic-template assumptions for table shape.
- **Study notes:** Slightly different template path than later `TABLES`-style modules.

### `sources/base-system/glibc/iconvdata/iso8859-3.c`
- **Purpose:** ISO-8859-3 wrapper using generic template.
- **Key symbols/config:** Includes `iso8859-3.h`; `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-generic.c`.
- **Risks:** Sparse mapping.
- **Study notes:** Legacy style module with generic template.

### `sources/base-system/glibc/iconvdata/iso8859-4.c`
- **Purpose:** ISO-8859-4 wrapper using generic template.
- **Key symbols/config:** Includes `iso8859-4.h`; `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-generic.c`.
- **Risks:** Low.
- **Study notes:** Functionally similar to other ISO-8859 wrappers.

### `sources/base-system/glibc/iconvdata/iso8859-5.c`
- **Purpose:** ISO-8859-5 wrapper.
- **Key symbols/config:** `TABLES <iso8859-5.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Low.
- **Study notes:** Straight table-based Cyrillic mapping module.

### `sources/base-system/glibc/iconvdata/iso8859-6.c`
- **Purpose:** ISO-8859-6 wrapper using generic template.
- **Key symbols/config:** Includes `iso8859-6.h`; `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-generic.c`.
- **Risks:** Sparse Arabic mapping and undefined slots.
- **Study notes:** Generic-template variant of 8-bit converters.

### `sources/base-system/glibc/iconvdata/iso8859-7.c`
- **Purpose:** ISO-8859-7 wrapper.
- **Key symbols/config:** `TABLES <iso8859-7.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Hole handling.
- **Study notes:** Also indirectly relevant to ISO-2022-JP-2 Greek G2 mapping logic in `iso8859-7jp.h`.

### `sources/base-system/glibc/iconvdata/iso8859-8.c`
- **Purpose:** ISO-8859-8 wrapper.
- **Key symbols/config:** `TABLES <iso8859-8.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Sparse mapping.
- **Study notes:** Standard wrapper profile.

### `sources/base-system/glibc/iconvdata/iso8859-9.c`
- **Purpose:** ISO-8859-9 wrapper using generic template.
- **Key symbols/config:** Includes `iso8859-9.h`; `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-generic.c`.
- **Risks:** Low.
- **Study notes:** Generic-template Latin variant.

### `sources/base-system/glibc/iconvdata/iso8859-9e.c`
- **Purpose:** ISO-8859-9E wrapper.
- **Key symbols/config:** `TABLES <iso8859-9e.h>`, `HAS_HOLES 0`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Table-only.
- **Study notes:** Separate extended variant from ISO-8859-9 core.

### `sources/base-system/glibc/iconvdata/iso_10367-box.c`
- **Purpose:** ISO_10367-BOX wrapper.
- **Key symbols/config:** `TABLES <iso_10367-box.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Sparse mapping.
- **Study notes:** Legacy box-drawing charset module.

### `sources/base-system/glibc/iconvdata/iso_11548-1.c`
- **Purpose:** ISO 11548-1 (Braille) `<->` UCS-4 converter.
- **Key symbols/config:** `BRAILLE_UCS_BASE 0x2800`; FROM does `0x2800|byte`; TO accepts only `U+2800..U+28FF`.
- **Dependencies/integration:** loop/skeleton only.
- **Risks:** Strict range check rejects non-Braille chars; otherwise simple and robust.
- **Study notes:** Clean example of algorithmic 1-byte mapping without external tables.

### `sources/base-system/glibc/iconvdata/iso_2033.c`
- **Purpose:** ISO_2033 wrapper.
- **Key symbols/config:** `TABLES <iso_2033.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Unmapped-byte errors expected.
- **Study notes:** No custom conversion logic.

### `sources/base-system/glibc/iconvdata/iso_5427-ext.c`
- **Purpose:** ISO_5427-EXT wrapper.
- **Key symbols/config:** `TABLES <iso_5427-ext.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Sparse mapping edge cases.
- **Study notes:** Companion to `iso_5427.c`.

### `sources/base-system/glibc/iconvdata/iso_5427.c`
- **Purpose:** ISO_5427 wrapper.
- **Key symbols/config:** `TABLES <iso_5427.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Undefined entries.
- **Study notes:** Table-driven legacy script mapping.

### `sources/base-system/glibc/iconvdata/iso_5428.c`
- **Purpose:** ISO_5428 wrapper.
- **Key symbols/config:** `TABLES <iso_5428.h>`, `HAS_HOLES 1`.
- **Dependencies/integration:** `8bit-gap.c`.
- **Risks:** Sparse map behavior and reverse-map non-bijectivity.
- **Study notes:** Same low-logic, table-heavy pattern as neighboring ISO_54xx modules.

