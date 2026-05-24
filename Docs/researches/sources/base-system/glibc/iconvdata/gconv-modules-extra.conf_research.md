# Research: sources/base-system/glibc/iconvdata/gconv-modules-extra.conf

Source group: `group-002303-cef5c23ae153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/cns11643l1.h`
- **Purpose:** Inline helpers for CNS 11643 plane 1 ⇄ UCS4 conversion.
- **Key symbols/config:** `cns11643l1_to_ucs4`, `ucs4_to_cns11643l1`, `__cns11643l1_to_ucs4_tab`, `__cns11643l1_from_ucs4_tab{1..14}`.
- **Dependencies:** `<gconv.h>` for `__UNKNOWN_10646_CHAR`; external mapping tables defined elsewhere.
- **Integration/risk/study notes:** Strict byte-range checks and `avail` handling; pointer rollback on invalid table hits is subtle and worth re-checking when debugging malformed EUC-TW/CNS input behavior.

### `sources/base-system/glibc/iconvdata/cns11643l2.h`
- **Purpose:** Inline helpers for CNS 11643 plane 2 ⇄ UCS4.
- **Key symbols/config:** `cns11643l2_to_ucs4`, `ucs4_to_cns11643l2`, `__cns11643l2_to_ucs4_tab`, `__cns11643_from_ucs4p0_tab`.
- **Dependencies:** `<gconv.h>`; shared UCS4→CNS table with per-entry plane marker (`'\2'` check).
- **Integration/risk/study notes:** Reverse mapping is gated to a Unicode range and marker byte; unsupported or mis-marked entries fail as unknown.

### `sources/base-system/glibc/iconvdata/cp10007.c`
- **Purpose:** Declares CP10007 (MacCyrillic) module using generic 8-bit gap framework.
- **Key symbols/config:** `TABLES <cp10007.h>`, `CHARSET_NAME "CP10007//"`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c` template + table header.
- **Integration/risk/study notes:** Fully defined 256-byte mapping expected; correctness lives in `cp10007.h`.

### `sources/base-system/glibc/iconvdata/cp1125.c`
- **Purpose:** CP1125 wrapper module.
- **Key symbols/config:** `TABLES <cp1125.h>`, `CHARSET_NAME "CP1125//"`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Straight template wiring; mapping quality/compatibility depends on table file.

### `sources/base-system/glibc/iconvdata/cp1250.c`
- **Purpose:** CP1250 wrapper.
- **Key symbols/config:** `TABLES <cp1250.h>`, `CHARSET_NAME`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Undefined code points intentionally exist; callers can hit conversion errors for unmapped bytes/chars.

### `sources/base-system/glibc/iconvdata/cp1251.c`
- **Purpose:** CP1251 wrapper.
- **Key symbols/config:** `TABLES <cp1251.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Same pattern as CP1250; behavior for holes is important for strict vs translit usage.

### `sources/base-system/glibc/iconvdata/cp1252.c`
- **Purpose:** CP1252 wrapper.
- **Key symbols/config:** `TABLES <cp1252.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Template-only module; edge behavior defined by table holes.

### `sources/base-system/glibc/iconvdata/cp1253.c`
- **Purpose:** CP1253 wrapper.
- **Key symbols/config:** `TABLES <cp1253.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** No custom logic; investigate table when Greek-specific mapping issues appear.

### `sources/base-system/glibc/iconvdata/cp1254.c`
- **Purpose:** CP1254 wrapper.
- **Key symbols/config:** `TABLES <cp1254.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Same wrapper model; holes drive error paths.

### `sources/base-system/glibc/iconvdata/cp1255.c`
- **Purpose:** Full custom CP1255 (Hebrew) converter with combining/composition handling in both directions.
- **Key symbols/config:** Stateful loop macros (`FROM_LOOP`/`TO_LOOP`), `to_ucs4`, `from_ucs4`, `comp_table_data`, `decomp_table`, `EMIT_SHIFT_TO_INIT`, compile-time verifies.
- **Dependencies:** `iconv/loop.c`, `iconv/skeleton.c`, `gconv` state (`__statep->__count`), `assert`.
- **Integration/risk/study notes:** Non-trivial buffered state and binary-search composition logic; flush-state correctness and canonical decomposition fallback are high-risk maintenance areas.

### `sources/base-system/glibc/iconvdata/cp1256.c`
- **Purpose:** CP1256 wrapper.
- **Key symbols/config:** `TABLES <cp1256.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** No custom state logic; mapping table determines behavior.

### `sources/base-system/glibc/iconvdata/cp1257.c`
- **Purpose:** CP1257 wrapper.
- **Key symbols/config:** `TABLES <cp1257.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Standard single-byte template converter.

### `sources/base-system/glibc/iconvdata/cp1258.c`
- **Purpose:** Custom CP1258 (Vietnamese) converter with combining-mark composition/decomposition.
- **Key symbols/config:** `to_ucs4`, `from_ucs4`, large `comp_table_data`/`decomp_table`, buffered state in `__count`, `EMIT_SHIFT_TO_INIT`.
- **Dependencies:** `iconv/loop.c`, `iconv/skeleton.c`, `assert`, `abort` paths for impossible cases.
- **Integration/risk/study notes:** Complex normalization-like behavior; subtle ordering/composition decisions can affect round-trip fidelity and buffer boundary correctness.

### `sources/base-system/glibc/iconvdata/cp737.c`
- **Purpose:** CP737 wrapper.
- **Key symbols/config:** `TABLES <cp737.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Uses external generated tables; undefined positions are expected.

### `sources/base-system/glibc/iconvdata/cp737.h`
- **Purpose:** CP737 mapping data (byte→UCS4 and reverse via gap-indexed table).
- **Key symbols/config:** `to_ucs4[256]`, `from_idx[]`, `from_ucs4[]`, generation comments using `gap.pl/gaptab.pl`.
- **Dependencies:** `struct gap` consumer in `8bit-gap.c`.
- **Integration/risk/study notes:** Data-only file; reverse mapping compression relies on correct `from_idx` math.

### `sources/base-system/glibc/iconvdata/cp770.c`
- **Purpose:** CP770 wrapper.
- **Key symbols/config:** `TABLES <cp770.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Fully defined table expected; no custom logic.

### `sources/base-system/glibc/iconvdata/cp771.c`
- **Purpose:** CP771 wrapper.
- **Key symbols/config:** `TABLES <cp771.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Straight template module.

### `sources/base-system/glibc/iconvdata/cp772.c`
- **Purpose:** CP772 wrapper.
- **Key symbols/config:** `TABLES <cp772.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Same template pattern.

### `sources/base-system/glibc/iconvdata/cp773.c`
- **Purpose:** CP773 wrapper.
- **Key symbols/config:** `TABLES <cp773.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Data-driven single-byte converter.

### `sources/base-system/glibc/iconvdata/cp774.c`
- **Purpose:** CP774 wrapper.
- **Key symbols/config:** `TABLES <cp774.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** No bespoke code path.

### `sources/base-system/glibc/iconvdata/cp775.c`
- **Purpose:** CP775 wrapper.
- **Key symbols/config:** `TABLES <cp775.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Sparse reverse mapping possible; hole handling matters.

### `sources/base-system/glibc/iconvdata/cp775.h`
- **Purpose:** CP775 mapping tables.
- **Key symbols/config:** `to_ucs4`, `from_idx`, `from_ucs4`, comments documenting generation pipeline.
- **Dependencies:** `8bit-gap.c` and `struct gap`.
- **Integration/risk/study notes:** Large static data; verify regenerated artifacts when upstream mappings change.

### `sources/base-system/glibc/iconvdata/csn_369103.c`
- **Purpose:** CSN_369103 wrapper.
- **Key symbols/config:** `TABLES <csn_369103.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Fully mapped single-byte charset module.

### `sources/base-system/glibc/iconvdata/cwi.c`
- **Purpose:** CWI wrapper.
- **Key symbols/config:** `TABLES <cwi.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Template-driven conversion only.

### `sources/base-system/glibc/iconvdata/dec-mcs.c`
- **Purpose:** DEC-MCS wrapper.
- **Key symbols/config:** `TABLES <dec-mcs.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Undefined positions are part of charset behavior.

### `sources/base-system/glibc/iconvdata/ebcdic-at-de-a.c`
- **Purpose:** EBCDIC-AT-DE-A wrapper using generic 8-bit converter.
- **Key symbols/config:** includes table header directly, `CHARSET_NAME`, `HAS_HOLES 1`, includes `8bit-generic.c`.
- **Dependencies:** `8bit-generic.c` expects `to_ucs4/from_ucs4` style tables in header.
- **Integration/risk/study notes:** Uses generic (non-gap) backend; table layout compatibility is critical.

### `sources/base-system/glibc/iconvdata/ebcdic-at-de.c`
- **Purpose:** EBCDIC-AT-DE generic wrapper.
- **Key symbols/config:** direct include `ebcdic-at-de.h`, `HAS_HOLES 1`, `8bit-generic.c`.
- **Dependencies:** header-provided tables.
- **Integration/risk/study notes:** Same as above; mapping definitions carry behavior.

### `sources/base-system/glibc/iconvdata/ebcdic-ca-fr.c`
- **Purpose:** EBCDIC-CA-FR generic wrapper.
- **Key symbols/config:** direct header include + `8bit-generic.c`.
- **Dependencies:** table header.
- **Integration/risk/study notes:** Hole semantics and EBCDIC control mappings are typical pain points.

### `sources/base-system/glibc/iconvdata/ebcdic-dk-no-a.c`
- **Purpose:** EBCDIC-DK-NO-A generic wrapper.
- **Key symbols/config:** direct header include, `HAS_HOLES 1`.
- **Dependencies:** `8bit-generic.c`.
- **Integration/risk/study notes:** Pure table-driven behavior.

### `sources/base-system/glibc/iconvdata/ebcdic-dk-no.c`
- **Purpose:** EBCDIC-DK-NO generic wrapper.
- **Key symbols/config:** direct header include, `HAS_HOLES 1`.
- **Dependencies:** `8bit-generic.c`.
- **Integration/risk/study notes:** No custom logic in this file.

### `sources/base-system/glibc/iconvdata/ebcdic-es-a.c`
- **Purpose:** EBCDIC-ES-A wrapper via gap backend.
- **Key symbols/config:** `TABLES <ebcdic-es-a.h>`, `HAS_HOLES 1`, `8bit-gap.c`.
- **Dependencies:** gap-style tables.
- **Integration/risk/study notes:** Must match `8bit-gap.c` expected table symbols.

### `sources/base-system/glibc/iconvdata/ebcdic-es-s.c`
- **Purpose:** EBCDIC-ES-S generic wrapper.
- **Key symbols/config:** direct header include + `8bit-generic.c`.
- **Dependencies:** table header.
- **Integration/risk/study notes:** Generic backend; no control flow complexity here.

### `sources/base-system/glibc/iconvdata/ebcdic-es.c`
- **Purpose:** EBCDIC-ES wrapper via gap backend.
- **Key symbols/config:** `TABLES <ebcdic-es.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Standard wrapper pattern.

### `sources/base-system/glibc/iconvdata/ebcdic-fi-se-a.c`
- **Purpose:** EBCDIC-FI-SE-A generic wrapper.
- **Key symbols/config:** direct header include, `HAS_HOLES 1`.
- **Dependencies:** `8bit-generic.c`.
- **Integration/risk/study notes:** Data correctness is in header.

### `sources/base-system/glibc/iconvdata/ebcdic-fi-se.c`
- **Purpose:** EBCDIC-FI-SE generic wrapper.
- **Key symbols/config:** direct header include + `8bit-generic.c`.
- **Dependencies:** table header.
- **Integration/risk/study notes:** No custom conversion logic.

### `sources/base-system/glibc/iconvdata/ebcdic-fr.c`
- **Purpose:** EBCDIC-FR generic wrapper.
- **Key symbols/config:** direct header include, `HAS_HOLES 1`.
- **Dependencies:** `8bit-generic.c`.
- **Integration/risk/study notes:** Same generic EBCDIC module pattern.

### `sources/base-system/glibc/iconvdata/ebcdic-is-friss.c`
- **Purpose:** EBCDIC-IS-FRISS wrapper via gap backend.
- **Key symbols/config:** `TABLES <ebcdic-is-friss.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Template-only module.

### `sources/base-system/glibc/iconvdata/ebcdic-it.c`
- **Purpose:** EBCDIC-IT generic wrapper.
- **Key symbols/config:** direct include `ebcdic-it.h`, `8bit-generic.c`.
- **Dependencies:** table header.
- **Integration/risk/study notes:** Behavior controlled by mapping data.

### `sources/base-system/glibc/iconvdata/ebcdic-pt.c`
- **Purpose:** EBCDIC-PT generic wrapper.
- **Key symbols/config:** direct header include, `HAS_HOLES 1`.
- **Dependencies:** `8bit-generic.c`.
- **Integration/risk/study notes:** Table-driven.

### `sources/base-system/glibc/iconvdata/ebcdic-uk.c`
- **Purpose:** EBCDIC-UK wrapper via gap backend.
- **Key symbols/config:** `TABLES <ebcdic-uk.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Gap-table integrity is main concern.

### `sources/base-system/glibc/iconvdata/ebcdic-us.c`
- **Purpose:** EBCDIC-US generic wrapper.
- **Key symbols/config:** direct `ebcdic-us.h`, `HAS_HOLES 1`, `8bit-generic.c`.
- **Dependencies:** mapping header.
- **Integration/risk/study notes:** Classic EBCDIC mapping module.

### `sources/base-system/glibc/iconvdata/ecma-cyrillic.c`
- **Purpose:** ECMA-CYRILLIC wrapper.
- **Key symbols/config:** `TABLES <ecma-cyrillic.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Full 256 mapping expected.

### `sources/base-system/glibc/iconvdata/euc-cn.c`
- **Purpose:** EUC-CN ⇄ UCS4 converter using GB2312 helpers.
- **Key symbols/config:** `FROM_LOOP`/`TO_LOOP`, uses `gb2312_to_ucs4` / `ucs4_to_gb2312`, EUC offset adjustments `+0x80`.
- **Dependencies:** `<gb2312.h>`, `iconv/loop.c`, `iconv/skeleton.c`, gconv error macros.
- **Integration/risk/study notes:** Strict multibyte validation and incomplete-input handling; conversion correctness depends on GB2312 table behavior.

### `sources/base-system/glibc/iconvdata/euc-jisx0213.c`
- **Purpose:** Stateful EUC-JISX0213 ⇄ UCS-4 conversion, including combining sequence handling.
- **Key symbols/config:** state in `__count`, `EMIT_SHIFT_TO_INIT`, `jisx0213_to_ucs4`, `ucs4_to_jisx0213`, composition table for marks (`02E5`, `02E9`, `0300`, `0301`, `309A`).
- **Dependencies:** `"jisx0213.h"`, `iconv/loop.c`, `iconv/skeleton.c`, `gconv.h`.
- **Integration/risk/study notes:** One of the most complex stateful modules; buffering/flush and combining behavior are prime regression surfaces.

### `sources/base-system/glibc/iconvdata/euc-jp.c`
- **Purpose:** EUC-JP ⇄ UCS4 converter covering ASCII/C1, JIS0201, JIS0208, JIS0212 paths.
- **Key symbols/config:** special mappings (`U+00A5`→`\x5c`, `U+203E`→`\x7e`), lead bytes `0x8e`/`0x8f`, helper calls to JIS tables.
- **Dependencies:** `<jis0201.h>`, `<jis0208.h>`, `<jis0212.h>`, iconv loop framework.
- **Integration/risk/study notes:** Multiple code sets and legacy compatibility mappings can cause non-obvious round-trip differences.

### `sources/base-system/glibc/iconvdata/euc-kr.c`
- **Purpose:** EUC-KR ⇄ UCS4 converter with KS C 5601 mapping.
- **Key symbols/config:** `euckr_from_ucs4` helper, special WON-sign handling (`U+20A9` → full-width WON bytes), ASCII/backslash note.
- **Dependencies:** `<ksc5601.h>`, iconv loop/skeleton.
- **Integration/risk/study notes:** Explicit policy choice around WON/backslash is interoperability-sensitive.

### `sources/base-system/glibc/iconvdata/euc-tw.c`
- **Purpose:** EUC-TW ⇄ UCS4 conversion for CNS 11643 plane 1 and multi-plane escape form.
- **Key symbols/config:** uses `cns11643l1_to_ucs4` and `cns11643_to_ucs4`; reverse via `ucs4_to_cns11643l1` then `ucs4_to_cns11643`.
- **Dependencies:** `<cns11643l1.h>`, `<cns11643.h>`, iconv framework.
- **Integration/risk/study notes:** Distinct 2-byte vs 4-byte EUC-TW forms make boundary/error handling critical.

### `sources/base-system/glibc/iconvdata/extra-module.mk`
- **Purpose:** Recursive make snippet to build extra iconv modules one-by-one.
- **Key symbols/config:** `extra-modules-left`, `extra-objs`, per-module target `$(objpfx)$(mod).so`.
- **Dependencies:** Make variables from parent build system (`link-libc-deps`, `build-module-asneeded`).
- **Integration/risk/study notes:** Relies on recursive `include extra-module.mk`; variable hygiene/order is important.

### `sources/base-system/glibc/iconvdata/gap.awk`
- **Purpose:** Builds `from_idx` gap ranges from sorted Unicode points.
- **Key symbols/config:** `tonum`, gap threshold `u - last > 6`, index offset accumulation.
- **Dependencies:** Used by generation scripts (`gen-8bit-gap*.sh`).
- **Integration/risk/study notes:** Threshold logic controls table compactness vs direct density; off-by-one here corrupts reverse mappings.

### `sources/base-system/glibc/iconvdata/gaptab.awk`
- **Purpose:** Emits packed `from_ucs4` byte array aligned with `from_idx` gaps.
- **Key symbols/config:** `fmt` prints 8 bytes/line; inserts zeroes for holes between ranges.
- **Dependencies:** Script pipelines in `gen-8bit-gap*.sh`.
- **Integration/risk/study notes:** Must stay consistent with `gap.awk` gap strategy; mismatch breaks lookup indexing.

### `sources/base-system/glibc/iconvdata/gb2312.h`
- **Purpose:** Inline GB2312 ⇄ UCS4 helpers and external table declarations.
- **Key symbols/config:** `gb2312_to_ucs4`, `ucs4_to_gb2312`, `__gb2312_to_ucs`, `__gb2312_from_ucs4_tab1..9`.
- **Dependencies:** `<gconv.h>`, table objects generated elsewhere.
- **Integration/risk/study notes:** Heavy switch-based mapping with direct literals; unknown/zero entries and `avail` handling define conversion strictness.

### `sources/base-system/glibc/iconvdata/gbgbk.c`
- **Purpose:** Byte-level conversion bridge between GBK and EUC-CN/GB2312 encodings (not via UCS4).
- **Key symbols/config:** `from_gbk_to_gb`, `from_gb_to_gbk`, explicit forbidden GBK ranges/exceptions, remap `0xA844 -> 0xA1AA`.
- **Dependencies:** iconv loop/skeleton macros; gconv error handling.
- **Integration/risk/study notes:** Contains compatibility compromises (documented non-round-trip cases); exception list accuracy is critical.

### `sources/base-system/glibc/iconvdata/gconv-modules`
- **Purpose:** Core iconv module registry and alias map.
- **Key symbols/config:** `alias` and `module` lines (`from`, `to`, module name, optional `cost`), canonical names ending `//`.
- **Dependencies:** Runtime gconv loader and module `.so` outputs.
- **Integration/risk/study notes:** This is routing policy; alias mistakes or cost changes alter resolution path globally.

### `sources/base-system/glibc/iconvdata/gconv-modules-extra.conf`
- **Purpose:** Extended alias/module configuration for many additional charsets.
- **Key symbols/config:** Large alias sets plus bidirectional module entries; often maps legacy labels to canonical names.
- **Dependencies:** Loaded by gconv configuration path; depends on matching built modules.
- **Integration/risk/study notes:** High blast radius for naming interoperability; typo/conflict can silently change charset selection.

### `sources/base-system/glibc/iconvdata/gconv.map`
- **Purpose:** Linker version script for gconv module symbols.
- **Key symbols/config:** exports `gconv`, `gconv_init`, `gconv_end`; hides all others (`local: *;`).
- **Dependencies:** Link step for shared objects.
- **Integration/risk/study notes:** ABI surface control; accidental export changes can break loader expectations.

### `sources/base-system/glibc/iconvdata/gen-8bit-gap-1.sh`
- **Purpose:** Generates ISO-8859-7 style gap tables with `0xA0`-based indexing variant.
- **Key symbols/config:** prints `iso88597_to_ucs4`, `from_idx`, `iso88597_from_ucs4`; uses `sed`, `sort -u`, `$AWK`.
- **Dependencies:** `gap.awk`, `gaptab.awk`, charmaps as input.
- **Integration/risk/study notes:** Script assumes specific charmaps format and field patterns.

### `sources/base-system/glibc/iconvdata/gen-8bit-gap.sh`
- **Purpose:** Generic generator for 8-bit tables with compressed reverse gap tables.
- **Key symbols/config:** emits `to_ucs4`, `from_idx`, `from_ucs4`.
- **Dependencies:** `gap.awk`, `gaptab.awk`, `sed/sort`.
- **Integration/risk/study notes:** Primary table-generation pipeline; malformed input produces broken static tables without compile-time semantic checks.

### `sources/base-system/glibc/iconvdata/gen-8bit.sh`
- **Purpose:** Generator for dense direct `to_ucs4` and direct-index `from_ucs4` tables (no gap index).
- **Key symbols/config:** emits `to_ucs4[256]` and sparse `from_ucs4[...]` initializer.
- **Dependencies:** input charmap format + shell tools.
- **Integration/risk/study notes:** Simpler output but potentially larger tables.

### `sources/base-system/glibc/iconvdata/georgian-academy.c`
- **Purpose:** GEORGIAN-ACADEMY wrapper.
- **Key symbols/config:** `TABLES <georgian-academy.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Full mapping expected.

### `sources/base-system/glibc/iconvdata/georgian-ps.c`
- **Purpose:** GEORGIAN-PS wrapper.
- **Key symbols/config:** `TABLES <georgian-ps.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Standard module wiring.

### `sources/base-system/glibc/iconvdata/gost_19768-74.c`
- **Purpose:** GOST_19768-74 wrapper.
- **Key symbols/config:** `TABLES <gost_19768-74.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Hole behavior likely relevant for strict conversions.

### `sources/base-system/glibc/iconvdata/greek-ccitt.c`
- **Purpose:** GREEK-CCITT wrapper.
- **Key symbols/config:** `TABLES <greek-ccitt.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Table fidelity determines interoperability with legacy teletext/CCITT usage.

### `sources/base-system/glibc/iconvdata/greek7-old.c`
- **Purpose:** GREEK7-OLD wrapper.
- **Key symbols/config:** `TABLES <greek7-old.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Legacy 7-bit-derived mapping represented in 8-bit table form.

### `sources/base-system/glibc/iconvdata/greek7.c`
- **Purpose:** GREEK7 wrapper.
- **Key symbols/config:** `TABLES <greek7.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Same wrapper template with sparse mapping.

### `sources/base-system/glibc/iconvdata/hp-greek8.c`
- **Purpose:** HP-GREEK8 wrapper.
- **Key symbols/config:** `TABLES <hp-greek8.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Data-driven conversion only.

### `sources/base-system/glibc/iconvdata/hp-roman8.c`
- **Purpose:** HP-ROMAN8 wrapper.
- **Key symbols/config:** `TABLES <hp-roman8.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Mature legacy mapping module.

### `sources/base-system/glibc/iconvdata/hp-roman9.c`
- **Purpose:** HP-ROMAN9 wrapper.
- **Key symbols/config:** `TABLES <hp-roman9.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Same template; mapping table is the core artifact.

### `sources/base-system/glibc/iconvdata/hp-thai8.c`
- **Purpose:** HP-THAI8 wrapper.
- **Key symbols/config:** `TABLES <hp-thai8.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Locale-specific table correctness is central.

### `sources/base-system/glibc/iconvdata/hp-turkish8.c`
- **Purpose:** HP-TURKISH8 wrapper.
- **Key symbols/config:** `TABLES <hp-turkish8.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** No custom algorithmic logic.

### `sources/base-system/glibc/iconvdata/ibm037.c`
- **Purpose:** IBM037 wrapper using generic backend.
- **Key symbols/config:** direct include `<ibm037.h>`, `HAS_HOLES 1`, `8bit-generic.c`.
- **Dependencies:** table header with expected symbols.
- **Integration/risk/study notes:** Generic backend chosen instead of gap template.

### `sources/base-system/glibc/iconvdata/ibm038.c`
- **Purpose:** IBM038 wrapper using generic backend.
- **Key symbols/config:** direct include `<ibm038.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-generic.c`.
- **Integration/risk/study notes:** Same EBCDIC-style generic pattern.

### `sources/base-system/glibc/iconvdata/ibm1004.c`
- **Purpose:** IBM1004 wrapper.
- **Key symbols/config:** `TABLES <ibm1004.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Simple table module.

### `sources/base-system/glibc/iconvdata/ibm1008.c`
- **Purpose:** IBM1008 wrapper.
- **Key symbols/config:** `TABLES <ibm1008.h>`, `HAS_HOLES 1`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Relies on large custom table in companion header.

### `sources/base-system/glibc/iconvdata/ibm1008.h`
- **Purpose:** Full IBM1008 mapping tables.
- **Key symbols/config:** `to_ucs4[256]`, `from_idx[]`, `from_ucs4[]`; includes Arabic presentation forms and private-use code points.
- **Dependencies:** `struct gap` consumer and wrapper `ibm1008.c`.
- **Integration/risk/study notes:** Presence of PUA/presentation-form mappings makes normalization and portability behavior potentially surprising.

### `sources/base-system/glibc/iconvdata/ibm1008_420.c`
- **Purpose:** Direct byte-to-byte bridge between IBM1008 and IBM420.
- **Key symbols/config:** `__from_ibm1008_to_ibm420[256]`, `__from_ibm420_to_ibm1008[256]`, loop bodies that remap single bytes.
- **Dependencies:** iconv loop/skeleton framework.
- **Integration/risk/study notes:** Not Unicode-mediated; deterministic but can encode historical compatibility quirks by design.

### `sources/base-system/glibc/iconvdata/ibm1025.c`
- **Purpose:** IBM1025 wrapper.
- **Key symbols/config:** `TABLES <ibm1025.h>`, `HAS_HOLES 0`.
- **Dependencies:** `8bit-gap.c`.
- **Integration/risk/study notes:** Fully mapped 8-bit converter with no custom control flow.

