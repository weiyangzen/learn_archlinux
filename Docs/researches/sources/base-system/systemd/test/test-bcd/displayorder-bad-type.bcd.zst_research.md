# Research: sources/base-system/systemd/test/test-bcd/displayorder-bad-type.bcd.zst

Source group: `group-009037-4b95e2f7f5f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-bcd/.gitattributes`
- Purpose: Marks BCD fixtures as binary so Git does not apply text diff/line-ending transforms.
- Important symbols/configuration: `*.bcd binary`, `*.bcd.zst binary`.
- Dependencies: Git attributes handling.
- Integration role: Protects fixture byte fidelity for `src/boot/test-bcd.c` and fuzz seed preparation.
- Risks: If removed/misconfigured, fixture corruption via EOL normalization can invalidate parser tests.
- Study notes: `test/meson.build` excludes `.gitattributes` from install, so protection is source-tree focused.

### FILE: `sources/base-system/systemd/test/test-bcd/corrupt.bcd.zst`
- Purpose: Negative fixture for structural corruption cases in BCD hive parsing.
- Important symbols/configuration: Used by `TEST(bad_bcd)` in `src/boot/test-bcd.c`; exercises `get_key()` / `get_key_value()` boundary/signature checks (`BAD_STRUCT`, `BAD_OFFSET`, `BAD_ARRAY`).
- Dependencies: Zstd decompression (`decompress_blob(COMPRESSION_ZSTD, ...)`), BCD parser internals in `bcd.c`.
- Integration role: Verifies parser rejects malformed offsets/sizes/signatures without crashing.
- Risks: Weakens memory-safety regression detection if fixture drifts from intended malformed patterns.
- Study notes: Exact byte-level corruptions are not readable in this view; behavior is inferred from test assertions and key names.

### FILE: `sources/base-system/systemd/test/test-bcd/description-bad-type.bcd.zst`
- Purpose: Negative fixture for invalid `description` value type.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL` for this file.
- Dependencies: `get_bcd_title()` check `description_value->data_type == REG_SZ`.
- Integration role: Guards title extraction path for type mismatch handling.
- Risks: If parser accepted wrong type, could misinterpret non-string data as UTF-16.
- Study notes: Mapping to `REG_SZ` failure is inferred from filename + parser checks.

### FILE: `sources/base-system/systemd/test/test-bcd/description-empty.bcd.zst`
- Purpose: Negative fixture for empty/invalid description payload.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: `get_bcd_title()` requires `description_value->data_size >= sizeof(char16_t)` and UTF-16 alignment.
- Integration role: Ensures empty description does not produce bogus title.
- Risks: Could regress into returning unterminated/invalid strings.
- Study notes: Likely targets `data_size` validation path.

### FILE: `sources/base-system/systemd/test/test-bcd/description-missing.bcd.zst`
- Purpose: Negative fixture for missing description key/value path.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: `get_subkey(... "Elements\\00012000004\\0")` and `get_key_value(..., "Element")`.
- Integration role: Validates safe failure when required BCD element is absent.
- Risks: Missing-key handling bugs could lead to invalid pointer traversal.
- Study notes: Filename suggests absence of element rather than malformed data type/size.

### FILE: `sources/base-system/systemd/test/test-bcd/description-too-small.bcd.zst`
- Purpose: Negative fixture for undersized description data.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: `get_bcd_title()` size checks on description value (`>= 1 UTF-16 char`, multiple of `sizeof(char16_t)`).
- Integration role: Covers minimum-length guardrails before UTF-16 title use.
- Risks: Off-by-one or short-buffer regressions around terminator handling.
- Study notes: Name strongly indicates `data_size` boundary violation.

### FILE: `sources/base-system/systemd/test/test-bcd/displayorder-bad-name.bcd.zst`
- Purpose: Negative fixture for invalid GUID characters in `displayorder` entry.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: `get_bcd_title()` GUID character whitelist (`- { } 0-9 a-f A-F`).
- Integration role: Prevents traversal using malformed object identifiers.
- Risks: If whitelist is bypassed, parser may follow unintended paths.
- Study notes: Likely fails inside GUID validation loop before subkey lookup.

### FILE: `sources/base-system/systemd/test/test-bcd/displayorder-bad-size.bcd.zst`
- Purpose: Negative fixture for invalid `displayorder` data length.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: `displayorder_value->data_size == sizeof(char16_t[sizeof("{GUID}\\0")])` check.
- Integration role: Enforces single-entry (non-multiboot) expectation in title extraction.
- Risks: Incorrect size acceptance can break GUID decoding bounds assumptions.
- Study notes: Filename aligns with `data_size` guard around `REG_MULTI_SZ` payload.

### FILE: `sources/base-system/systemd/test/test-bcd/displayorder-bad-type.bcd.zst`
- Purpose: Negative fixture for wrong registry type on `displayorder`.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: `displayorder_value->data_type == REG_MULTI_SZ`.
- Integration role: Confirms strict type requirement before GUID parsing.
- Risks: Type confusion if non-`REG_MULTI_SZ` accepted could expose parser to malformed layouts.
- Study notes: Name maps directly to type-check branch in `get_bcd_title()`.

### FILE: `sources/base-system/systemd/test/test-bcd/empty.bcd.zst`
- Purpose: Minimal/empty negative fixture for top-level BCD rejection.
- Important symbols/configuration: `TEST(get_bcd_title)` expects `NULL`.
- Dependencies: Base checks in `get_bcd_title()` (`HIVE_CELL_OFFSET < len`, base block signature/version/type/seqnums).
- Integration role: Ensures short/empty blobs fail fast.
- Risks: Missing early-length guard would risk out-of-bounds access.
- Study notes: Small compressed size suggests truncated/near-empty payload.

### FILE: `sources/base-system/systemd/test/test-bcd/win10.bcd.zst`
- Purpose: Primary positive fixture representing a valid Windows 10 BCD hive.
- Important symbols/configuration: `TEST(get_bcd_title)` expects UTF-16 title `u"Windows 10"`; also used by `TEST(base_block)` as baseline for mutation checks.
- Dependencies: Full happy path through `get_key()`, `get_subkey()`, `get_key_value()`, `REG_MULTI_SZ` displayorder parsing, `REG_SZ` description extraction.
- Integration role: Canonical known-good sample for parser correctness and regression detection.
- Risks: If fixture changes, expected title and structural assumptions in base-block corruption tests may fail.
- Study notes: Also included in OSS-Fuzz seed corpus (`tools/oss-fuzz.sh` unpacks all `test/test-bcd/*.zst`).

