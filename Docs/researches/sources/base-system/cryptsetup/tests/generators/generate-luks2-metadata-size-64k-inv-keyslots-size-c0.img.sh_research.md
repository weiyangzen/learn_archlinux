# Research: sources/base-system/cryptsetup/tests/generators/generate-luks2-metadata-size-64k-inv-keyslots-size-c0.img.sh

Source group: `group-001301-ddbb1f6483db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `generate-luks2-area-in-json-hdr-space-json0.img.sh`
- **Purpose:** Creates a primary-header JSON where keyslot `0` area points into LUKS2 header space (`offset = 2*hdr_size*512-1`, `size=1`), then deliberately kills header1.
- **Key symbols/config:** `OFFS`, `LEN`, `.keyslots."0".area.offset/size`, `LUKS2_HDR_SIZE`, `LUKS2_JSON_SIZE`.
- **Dependencies:** `lib.sh`, `_jq`, `write_luks2_json`, `lib_mangle_json_hdr0_kill_hdr1`, `read_luks2_json0`.
- **Integration role:** Negative test vector for area-boundary validation and header recovery behavior.
- **Risks:** Off-by-one boundary logic is subtle; relies on JSON length fitting fixed metadata area.
- **Study notes:** Good reference for “area enters metadata zone” condition.

### `generate-luks2-argon2-leftover-params.img.sh`
- **Purpose:** Switches keyslot `1` KDF type to `pbkdf2` while leaving incompatible/leftover fields from previous KDF object.
- **Key symbols/config:** `.keyslots."1".kdf.type/iterations/hash`, `obj_len` vs `new_obj_len`.
- **Dependencies:** `lib.sh` helpers for JSON write/mangle/checksum and `_jq`.
- **Integration role:** Validates parser strictness for mixed KDF parameter sets.
- **Risks:** Assumes object length increase (`+2`) is stable across base JSON fixture layout.
- **Study notes:** Useful for schema-evolution/backward-compat bugs.

### `generate-luks2-correct-full-json0.img.sh`
- **Purpose:** Fills primary JSON almost to max allowed size with valid syntax, keeps checksum valid, kills secondary header.
- **Key symbols/config:** `PATTERN`, `KEY`, `remain = LUKS2_JSON_SIZE*512 - ...`, `repeat_str`.
- **Dependencies:** `strindex`, `_dd`, `lib_mangle_json_hdr0_kill_hdr1`.
- **Integration role:** Stress test for maximum-size *valid* compact JSON.
- **Risks:** String formatting and offset math are fragile; shell quoting/printf mistakes can corrupt payload.
- **Study notes:** Distinguishes max-size JSON from malformed-overflow cases.

### `generate-luks2-corrupted-hdr0-with-correct-chks.img.sh`
- **Purpose:** Produces malformed JSON in primary metadata but recomputes checksum correctly.
- **Key symbols/config:** `json_new_str` appended with repeated phrase; writes full JSON area.
- **Dependencies:** `_dd`, `lib_mangle_json_hdr0`, checksum helpers.
- **Integration role:** Tests that checksum validity does not imply JSON validity.
- **Risks:** Payload length loop depends on exact cutoff semantics (`<=`).
- **Study notes:** Clear example of “integrity pass, semantic fail.”

### `generate-luks2-corrupted-hdr1-with-correct-chks.img.sh`
- **Purpose:** Same as previous, but corruption/checksum-valid state applied to secondary header JSON.
- **Key symbols/config:** Operates on `json1`, final call `lib_mangle_json_hdr1`.
- **Dependencies:** `lib.sh` read/write secondary helpers.
- **Integration role:** Secondary-metadata corruption case for recovery path selection.
- **Risks:** Recovery policy may differ by implementation; this test isolates header1 behavior.
- **Study notes:** Pair with hdr0 variant for symmetry.

### `generate-luks2-invalid-checksum-both-hdrs.img.sh`
- **Purpose:** Injects arbitrary checksum bytes into both binary headers.
- **Key symbols/config:** `CHKS0`, `CHKS1` from fixed strings; `write_checksum`, `write_luks2_bin_hdr1`.
- **Dependencies:** `calc_sha256_checksum_stdin`, low-level checksum-field writers.
- **Integration role:** Generates deterministic “checksum field not matching real area hash” corpus.
- **Risks:** In-script `check` only compares stored checksum field to expected injected value, not full metadata hash recomputation.
- **Study notes:** Understand distinction between fixture self-check and runtime validator behavior.

### `generate-luks2-invalid-checksum-hdr0.img.sh`
- **Purpose:** Writes arbitrary checksum into primary binary header only.
- **Key symbols/config:** `CHKS0` set from fixed phrase.
- **Dependencies:** `write_checksum`, `lib_hdr0_checksum`.
- **Integration role:** Single-header checksum corruption scenario.
- **Risks:** Same caveat: check validates injected field consistency, not cryptographic correctness against content.
- **Study notes:** Minimal checksum-tamper fixture.

### `generate-luks2-invalid-checksum-hdr1.img.sh`
- **Purpose:** Writes arbitrary checksum into secondary binary header only.
- **Key symbols/config:** `CHKS1`, `write_luks2_bin_hdr1`.
- **Dependencies:** Secondary header extraction/write in `lib.sh`.
- **Integration role:** Isolates checksum corruption to fallback header.
- **Risks:** Depends on correct staging of `$TMPDIR/hdr1`.
- **Study notes:** Completes hdr0/hdr1/both checksum matrix.

### `generate-luks2-invalid-json-size-c0.img.sh`
- **Purpose:** Sets `.config.json_size` too large (`+4096` beyond metadata JSON capacity), kills secondary.
- **Key symbols/config:** `JS=$(((LUKS2_HDR_SIZE-LUKS2_BIN_HDR_SIZE)*512+4096))`.
- **Dependencies:** `_jq`, `write_luks2_json`, `lib_mangle_json_hdr0_kill_hdr1`.
- **Integration role:** Invalid config-vs-physical JSON-size test.
- **Risks:** Stores JSON size as string; validators must parse numeric string robustly.
- **Study notes:** One side of out-of-range boundary pair (c0/c1).

### `generate-luks2-invalid-json-size-c1.img.sh`
- **Purpose:** Sets `.config.json_size` too small (`-4096`), kills secondary.
- **Key symbols/config:** `JS=$(((...)*512-4096))`.
- **Dependencies:** same as c0.
- **Integration role:** Lower-bound invalid JSON-size case.
- **Risks:** Might still be aligned and superficially plausible; catches strict range checks.
- **Study notes:** Complement to c0 upper-bound overflow.

### `generate-luks2-invalid-json-size-c2.img.sh`
- **Purpose:** Creates mismatch between binary header metadata-size fields and JSON `config.json_size`.
- **Key symbols/config:** `TEST_MDA_SIZE=LUKS2_HDR_SIZE_32K`, `TEST_JSN_SIZE`, `write_bin_hdr_size`, `write_bin_hdr_offset`.
- **Dependencies:** full bin/json writer helpers for both headers.
- **Integration role:** Cross-layer consistency test (bin header vs JSON config).
- **Risks:** Multi-variable size arithmetic increases chance of accidental false positives.
- **Study notes:** Important for parser logic that combines both metadata sources.

### `generate-luks2-invalid-keyslots-size-c0.img.sh`
- **Purpose:** Sets `config.keyslots_size` too large (extends toward data segment).
- **Key symbols/config:** `OFFS=2*LUKS2_HDR_SIZE*512`, formula using `.segments."0".offset`.
- **Dependencies:** `_jq`, header0 mangle + header1 kill.
- **Integration role:** Invalid keyslots region extent validation.
- **Risks:** Numeric-string conversions in jq pipelines can hide type bugs.
- **Study notes:** Encodes “keyslots_size exceeds legal metadata span.”

### `generate-luks2-invalid-keyslots-size-c1.img.sh`
- **Purpose:** Makes `config.keyslots_size` unaligned by subtracting 1.
- **Key symbols/config:** modulus check `% 4096`.
- **Dependencies:** standard JSON rewrite + killed header1 path.
- **Integration role:** Alignment enforcement case.
- **Risks:** Depends on baseline value being aligned first.
- **Study notes:** Simple but high-signal alignment negative test.

### `generate-luks2-invalid-keyslots-size-c2.img.sh`
- **Purpose:** Sets `config.keyslots_size` below sum of keyslot area sizes.
- **Key symbols/config:** `[.keyslots[].area.size] | add - 4096`.
- **Dependencies:** jq aggregation over keyslot areas.
- **Integration role:** Capacity-underflow validation for keyslot container.
- **Risks:** Assumes all `area.size` entries are parseable numeric strings.
- **Study notes:** Good invariant test: declared pool must cover actual allocations.

### `generate-luks2-invalid-object-type-json0.img.sh`
- **Purpose:** Wraps valid JSON object into array so top-level type is not object.
- **Key symbols/config:** `json_str="[$json_str]"`.
- **Dependencies:** direct `_dd` overwrite, checksum recompute via `lib_mangle_json_hdr0_kill_hdr1`.
- **Integration role:** Top-level schema type enforcement.
- **Risks:** Still well-formed JSON; only semantic/type validation catches it.
- **Study notes:** Distinguishes parser syntax validity from schema validity.

### `generate-luks2-invalid-opening-char-json0.img.sh`
- **Purpose:** Prefixes JSON with leading space (non-compact opening char behavior).
- **Key symbols/config:** `json_str=" $json_str"`.
- **Dependencies:** `_dd`, checksum-preserving mangle.
- **Integration role:** Tests strictness of first-byte expectations.
- **Risks:** Some JSON parsers allow leading whitespace; spec/implementation policy mismatch possible.
- **Study notes:** Useful when debugging compact-vs-permissive parse modes.

### `generate-luks2-invalid-tokens.img.sh`
- **Purpose:** Replaces `.tokens` object with scalar integer `42` in both headers.
- **Key symbols/config:** `del(.tokens) | .tokens = 42`.
- **Dependencies:** writes both json0/json1, mangles both headers.
- **Integration role:** Top-level object-member type validation.
- **Risks:** Both headers mutated identically, so recovery cannot fall back to a valid copy.
- **Study notes:** Strong negative fixture for token object typing.

### `generate-luks2-invalid-top-objects.img.sh`
- **Purpose:** Corrupts multiple top-level member types (`tokens`, `digests`, `keyslots`, `segments`).
- **Key symbols/config:** assigns `42`, `[]`, `"hi"` to expected object maps.
- **Dependencies:** dual-header rewrite path.
- **Integration role:** Multi-failure schema robustness case.
- **Risks:** Failure localization may be ambiguous; parser may stop at first violation.
- **Study notes:** Good for validator error-order behavior.

### `generate-luks2-keyslot-invalid-af.img.sh`
- **Purpose:** Sets keyslot0 `af.type` to numeric `42` (wrong type/value class).
- **Key symbols/config:** `.keyslots."0".af.type = 42`.
- **Dependencies:** standard dual-header mutation path.
- **Integration role:** Keyslot anti-forensic parameter validation.
- **Risks:** Parser may coerce types if not strict.
- **Study notes:** Focuses on nested member type safety.

### `generate-luks2-keyslot-invalid-area-size.img.sh`
- **Purpose:** Sets keyslot0 area size to `UINT64_MAX` string.
- **Key symbols/config:** `"18446744073709551615"`.
- **Dependencies:** JSON edit + header recompute.
- **Integration role:** Overflow/upper-bound handling in area arithmetic.
- **Risks:** Later addition operations may wrap if code uses unsigned math unsafely.
- **Study notes:** Classic integer overflow trigger value.

### `generate-luks2-keyslot-invalid-area.img.sh`
- **Purpose:** Replaces keyslot0 `area` object with scalar `42`.
- **Key symbols/config:** `del(.keyslots."0".area) | .keyslots."0".area = 42`.
- **Dependencies:** dual-header mutation.
- **Integration role:** Required-object enforcement for keyslot area layout.
- **Risks:** Downstream code assuming object keys may crash if not guarded.
- **Study notes:** Minimal nested-object type violation.

### `generate-luks2-keyslot-invalid-objects.img.sh`
- **Purpose:** Sets keyslot0 `kdf` and `af` to scalar values.
- **Key symbols/config:** `.keyslots."0".kdf = 42`, `.af = 42`.
- **Dependencies:** dual-header mutation.
- **Integration role:** Combined keyslot subobject-type validation.
- **Risks:** Tests multiple nested violations simultaneously.
- **Study notes:** Good for validating comprehensive error coverage.

### `generate-luks2-keyslot-missing-digest.img.sh`
- **Purpose:** Removes one keyslot reference from `digests."0".keyslots`.
- **Key symbols/config:** `arr_len`, `del(.digests."0".keyslots[0])`.
- **Dependencies:** primary-only mutation + secondary kill.
- **Integration role:** Relationship integrity between keyslots and digests.
- **Risks:** If baseline array order changes, semantics of removed entry change.
- **Study notes:** Tests “unbound keyslot” condition.

### `generate-luks2-keyslot-too-many-digests.img.sh`
- **Purpose:** Duplicates digest object and maps keyslot `1` to another digest.
- **Key symbols/config:** `.digests."1" = .digests."0"`, `.digests."1".keyslots=["1"]`.
- **Dependencies:** primary rewrite + secondary kill.
- **Integration role:** Validates one-keyslot-to-one-digest constraints.
- **Risks:** Depends on baseline keyslot IDs existing.
- **Study notes:** Cross-reference cardinality negative test.

### `generate-luks2-metadata-size-128k-secondary.img.sh`
- **Purpose:** Builds 128KiB metadata layout and keeps only secondary header valid (primary killed).
- **Key symbols/config:** `TEST_MDA_SIZE=LUKS2_HDR_SIZE_128K`, recomputed `JSON_DIFF`, `JSON_SIZE`, `KEYSLOTS_OFFSET`, `write_bin_hdr_offset`.
- **Dependencies:** advanced bin/json sizing helpers.
- **Integration role:** Auto-recovery validation from non-default secondary metadata size.
- **Risks:** Multiple derived offsets; any mismatch invalidates fixture intent.
- **Study notes:** Pattern reused across all `*-secondary` metadata-size scripts.

### `generate-luks2-metadata-size-128k.img.sh`
- **Purpose:** Same 128KiB layout but primary is valid and secondary is killed.
- **Key symbols/config:** same as previous without `write_bin_hdr_offset` flow.
- **Dependencies:** same size-adjustment helpers.
- **Integration role:** Primary-header acceptance for allowed non-default metadata sizes.
- **Risks:** Incorrect header-size fields can masquerade as JSON validation bugs.
- **Study notes:** Baseline for allowed-size acceptance matrix.

### `generate-luks2-metadata-size-16k-secondary.img.sh`
- **Purpose:** Secondary-valid/primary-killed case at default 16KiB metadata size.
- **Key symbols/config:** `TEST_MDA_SIZE=LUKS2_HDR_SIZE`.
- **Dependencies:** same metadata-size scaffold.
- **Integration role:** Recovery-path sanity check at default size.
- **Risks:** `JSON_DIFF` becomes zero; edge behavior differs from non-default sizes.
- **Study notes:** Useful control case for secondary recovery.

### `generate-luks2-metadata-size-1m-secondary.img.sh`
- **Purpose:** Secondary-valid recovery case with 1MiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_1M`, offset/size recalculations.
- **Dependencies:** same as other secondary-size generators.
- **Integration role:** Large metadata coverage for recovery logic.
- **Risks:** Larger writes increase chance of truncation/copy mistakes in tests.
- **Study notes:** Stresses scaling behavior.

### `generate-luks2-metadata-size-1m.img.sh`
- **Purpose:** Primary-valid, secondary-killed for 1MiB metadata.
- **Key symbols/config:** same 1MiB formulas.
- **Dependencies:** size-aware json/bin header writers.
- **Integration role:** Acceptance test for allowed 1MiB metadata setting.
- **Risks:** Requires coherent `.config.json_size`, keyslot offsets, and bin hdr size fields.
- **Study notes:** Companion to 1m-secondary.

### `generate-luks2-metadata-size-256k-secondary.img.sh`
- **Purpose:** Secondary-valid recovery vector for 256KiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_256K`.
- **Dependencies:** same pattern.
- **Integration role:** Mid-size recovery coverage.
- **Risks:** None unique beyond arithmetic consistency.
- **Study notes:** Part of allowed-size sweep.

### `generate-luks2-metadata-size-256k.img.sh`
- **Purpose:** Primary-valid vector for 256KiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_256K`, `TEST_JSN_SIZE`, `JSON_SIZE`.
- **Dependencies:** same pattern.
- **Integration role:** Valid non-default metadata acceptance.
- **Risks:** Duplicated template; maintenance drift across similar files.
- **Study notes:** Near-identical to other primary-size scripts.

### `generate-luks2-metadata-size-2m-secondary.img.sh`
- **Purpose:** Secondary-valid recovery vector for 2MiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_2M`.
- **Dependencies:** same pattern + header1 offset write.
- **Integration role:** Large metadata recovery acceptance.
- **Risks:** Very large area calculations can expose integer assumptions in consumers.
- **Study notes:** High-size boundary within allowed set.

### `generate-luks2-metadata-size-2m.img.sh`
- **Purpose:** Primary-valid vector for 2MiB metadata.
- **Key symbols/config:** same 2MiB calculations.
- **Dependencies:** same.
- **Integration role:** Non-default allowed-size positive case.
- **Risks:** Template duplication risk.
- **Study notes:** Pair with secondary counterpart.

### `generate-luks2-metadata-size-32k-secondary.img.sh`
- **Purpose:** Secondary-valid recovery case for 32KiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_32K`.
- **Dependencies:** standard size-adjustment path.
- **Integration role:** Small non-default recovery validation.
- **Risks:** Small-size cases are sensitive to off-by-one in keyslot offsets.
- **Study notes:** Good first non-default size to debug.

### `generate-luks2-metadata-size-32k.img.sh`
- **Purpose:** Primary-valid case for 32KiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_32K`.
- **Dependencies:** same as size family.
- **Integration role:** Allowed-size acceptance with minimal enlargement.
- **Risks:** Duplication across many size files can hide inconsistent edits.
- **Study notes:** Canonical example for non-default metadata setup.

### `generate-luks2-metadata-size-4m-secondary.img.sh`
- **Purpose:** Secondary-valid recovery vector at 4MiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_4M`.
- **Dependencies:** same pattern.
- **Integration role:** Upper large-size recovery path.
- **Risks:** Heavy I/O fixture, may slow test suites.
- **Study notes:** Tests parser behavior on largest listed metadata size.

### `generate-luks2-metadata-size-4m.img.sh`
- **Purpose:** Primary-valid 4MiB metadata vector.
- **Key symbols/config:** same 4MiB derived variables.
- **Dependencies:** standard helpers.
- **Integration role:** Acceptance of largest configured metadata size in this set.
- **Risks:** Same as above + duplicated-template maintenance.
- **Study notes:** Completes positive allowed-size matrix.

### `generate-luks2-metadata-size-512k-secondary.img.sh`
- **Purpose:** Secondary-valid recovery case for 512KiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_512K`.
- **Dependencies:** same size-family helpers.
- **Integration role:** Mid-large recovery coverage.
- **Risks:** None unique; arithmetic coherence is key.
- **Study notes:** Representative of common non-default production-like size.

### `generate-luks2-metadata-size-512k.img.sh`
- **Purpose:** Primary-valid case for 512KiB metadata.
- **Key symbols/config:** `JSON_DIFF`, `JSON_SIZE`, `KEYSLOTS_OFFSET`.
- **Dependencies:** same.
- **Integration role:** Positive validation for 512KiB metadata.
- **Risks:** Template drift.
- **Study notes:** Pair with secondary version.

### `generate-luks2-metadata-size-64k-inv-area-c0.img.sh`
- **Purpose:** 64KiB metadata where keyslot area trespasses JSON area by 1 byte.
- **Key symbols/config:** `KEYSLOTS_OFFSET = TEST_MDA_SIZE*1024-1`, `JSON_DIFF ... -1`.
- **Dependencies:** size-aware rewrites + secondary kill.
- **Integration role:** Boundary-overlap negative test under non-default metadata size.
- **Risks:** One-byte overlap can be easy to miss in validators.
- **Study notes:** Precise off-by-one overlap fixture.

### `generate-luks2-metadata-size-64k-inv-area-c1.img.sh`
- **Purpose:** 64KiB metadata where keyslot `7` area is shifted to overflow keyslots area.
- **Key symbols/config:** `.keyslots."7".area.offset = config.keyslots_size + mda - area.size + 1`.
- **Dependencies:** jq math with `mda`, size-aware mangling.
- **Integration role:** Upper-bound overflow check for keyslot area placement.
- **Risks:** Formula assumes keyslot `7` exists and has stable fields.
- **Study notes:** Good example of computed out-of-bounds placement.

### `generate-luks2-metadata-size-64k-inv-keyslots-size-c0.img.sh`
- **Purpose:** 64KiB metadata with `config.keyslots_size` oversized into data segment space.
- **Key symbols/config:** `.config.keyslots_size = off - mda + 4096`.
- **Dependencies:** same 64k scaffolding + jq arithmetic.
- **Integration role:** Confirms keyslots region/data offset consistency checks with non-default metadata.
- **Risks:** Tight coupling to hardcoded `DATA_OFFSET`.
- **Study notes:** Cross-field consistency negative test.

### `generate-luks2-metadata-size-64k-secondary.img.sh`
- **Purpose:** Secondary-valid/primary-killed case for 64KiB metadata.
- **Key symbols/config:** `LUKS2_HDR_SIZE_64K`.
- **Dependencies:** standard secondary-size pattern.
- **Integration role:** Recovery path at 64KiB allowed size.
- **Risks:** None unique.
- **Study notes:** Baseline for 64k-related invalid variants above.

### `generate-luks2-metadata-size-64k.img.sh`
- **Purpose:** Primary-valid case for 64KiB metadata.
- **Key symbols/config:** same size variables.
- **Dependencies:** standard helper stack.
- **Integration role:** Positive allowed-size acceptance for 64KiB.
- **Risks:** None beyond template duplication.
- **Study notes:** Companion to 64k-secondary and 64k-invalid variants.

### `generate-luks2-metadata-size-invalid-secondary.img.sh`
- **Purpose:** Secondary header has bogus metadata size field; primary killed so recovery must rely on secondary content.
- **Key symbols/config:** `TEST_MDA_SIZE_BOGUS_BYTES = TEST_MDA_SIZE*512*2*1024`.
- **Dependencies:** `write_bin_hdr_size` with intentionally absurd value.
- **Integration role:** Tests tolerance/handling of inconsistent secondary bin-header size.
- **Risks:** Bogus size may trigger very different failure modes across implementations.
- **Study notes:** Important malformed-bin-header case.

### `generate-luks2-metadata-size-invalid.img.sh`
- **Purpose:** Both headers get bogus metadata size in binary headers; secondary is killed.
- **Key symbols/config:** both hdr0/hdr1 size fields set to `TEST_MDA_SIZE_BOGUS_BYTES`.
- **Dependencies:** same as previous but dual-header corruption.
- **Integration role:** Primary-path invalid metadata-size field handling.
- **Risks:** Could blur root cause if parser also rejects other fields first.
- **Study notes:** Pair with `...invalid-secondary` for failover contrast.

### `generate-luks2-missing-keyslot-referenced-in-digest.img.sh`
- **Purpose:** Adds digest keyslot reference to non-existent keyslot ID.
- **Key symbols/config:** `missks` computed as max key + 1; appends to `digests."0".keyslots`.
- **Dependencies:** jq `getpath/setpath` usage.
- **Integration role:** Referential-integrity validation between digests and keyslots.
- **Risks:** Assumes numeric-string key naming convention.
- **Study notes:** Good template for generating missing-reference fixtures.

### `generate-luks2-missing-keyslot-referenced-in-token.img.sh`
- **Purpose:** Token `0` references an existing and a missing keyslot.
- **Key symbols/config:** `.tokens += {"0":{"type":"dummy","keyslots":["0", missks]}}`.
- **Dependencies:** jq object merge; primary rewrite + secondary kill.
- **Integration role:** Referential-integrity check in token-keyslot relation.
- **Risks:** Injects new token object, so failures may be token-schema vs reference-specific.
- **Study notes:** Complements digest-reference missing-keyslot case.

### `generate-luks2-missing-segment-referenced-in-digest.img.sh`
- **Purpose:** Digest references a non-existent segment ID.
- **Key symbols/config:** `missseg = max(segment keys)+1`, append to `digests."0".segments`.
- **Dependencies:** jq path operations.
- **Integration role:** Digest-to-segment referential integrity test.
- **Risks:** Assumes ordered numeric segment keys.
- **Study notes:** Parallel to missing-keyslot-in-digest case.

### `generate-luks2-missing-trailing-null-byte-json0.img.sh`
- **Purpose:** Fills JSON area so no trailing NUL byte remains after terminating JSON text.
- **Key symbols/config:** `PATTERN`, `KEY`, `remain = ...-1` (no terminator reserve).
- **Dependencies:** `strindex`, `repeat_str`, `_dd`.
- **Integration role:** Validates strict requirement for NUL termination in fixed-size JSON area.
- **Risks:** Offset/length math is delicate; easy to accidentally leave a NUL.
- **Study notes:** Distinct from malformed JSON; JSON text itself can still be valid.

### `generate-luks2-non-compact-json-4k-token-0.img.sh`
- **Purpose:** Creates valid non-compact JSON with inserted 4KiB-aligned whitespace and token `0`.
- **Key symbols/config:** `json_fill_len = 4096 - (len % 4096)`, sed inserts whitespace near `"type":"luks2"`.
- **Dependencies:** `sed`, `_dd`, dual-header mangle.
- **Integration role:** Tests write-optimization behavior with larger non-compact JSON and alignment boundaries.
- **Risks:** Uses `echo -e`, which can be shell/escape-sensitive.
- **Study notes:** Targets stale-trailing-bytes regression after compact rewrite.

### `generate-luks2-non-compact-json-token-0.img.sh`
- **Purpose:** Similar to previous but minimal whitespace expansion (not 4K aligned).
- **Key symbols/config:** sed adds single space after `"type":`.
- **Dependencies:** `sed`, `_dd`, dual-header checksum path.
- **Integration role:** Lightweight non-compact JSON handling test.
- **Risks:** Small diff may be normalized by some tooling, reducing test sensitivity.
- **Study notes:** Good baseline before 4K-aligned variant.

### `generate-luks2-non-null-byte-beyond-json0.img.sh`
- **Purpose:** Appends illegal non-NUL byte (`X`) immediately after valid JSON terminator.
- **Key symbols/config:** `json_str="$json_str"X`.
- **Dependencies:** `_dd`, header0 mangle + header1 kill.
- **Integration role:** Checks enforcement of zero-filled trailing bytes.
- **Risks:** Readback utilities that trim NUL only may preserve trailing junk by design.
- **Study notes:** Single-byte contamination case.

### `generate-luks2-non-null-bytes-beyond-json0.img.sh`
- **Purpose:** Injects a long quote payload into trailing bytes beyond original JSON end.
- **Key symbols/config:** `QUOTE`, `SPACE`, writes at `json_len_orig + SPACE`.
- **Dependencies:** `_dd` skip/count extraction for verification.
- **Integration role:** Detects acceptance/rejection of non-zero garbage after JSON.
- **Risks:** Depends on unchanged original JSON length and exact placement.
- **Study notes:** Multi-byte contamination counterpart to single `X` case.

### `generate-luks2-overlapping-areas-c0-json0.img.sh`
- **Purpose:** Makes keyslot areas `6` and `7` exactly identical (same offset and size).
- **Key symbols/config:** `.keyslots."7".area.offset/size = .keyslots."6"...`.
- **Dependencies:** jq rewrite + primary-only mangle.
- **Integration role:** Overlap detection test (full duplicate extents).
- **Risks:** Requires both keyslots to exist in base JSON.
- **Study notes:** Strongest overlap case: identical ranges.

### `generate-luks2-overlapping-areas-c1-json0.img.sh`
- **Purpose:** Makes area `7` fully contained inside area `6`.
- **Key symbols/config:** `offset+1`, `size-1`.
- **Dependencies:** jq numeric-string arithmetic.
- **Integration role:** Nested-overlap detection case.
- **Risks:** If original size is tiny, `size-1` can become invalid/non-positive.
- **Study notes:** Includes guard in check for `size > 0`.

### `generate-luks2-overlapping-areas-c2-json0.img.sh`
- **Purpose:** Places area `7` so it crosses area `6` boundary by one byte.
- **Key symbols/config:** `offset = area6.offset + area6.size - 1`.
- **Dependencies:** jq aggregate math.
- **Integration role:** Partial-overlap boundary test.
- **Risks:** One-byte cross cases commonly missed in naive interval checks.
- **Study notes:** Completes overlap trilogy (equal, contained, crossing).

### `generate-luks2-pbkdf2-leftover-params-0.img.sh`
- **Purpose:** Changes keyslot `2` KDF to `argon2i` while adding `pbkdf2`-style fields (`iterations`, `hash`), leaving mixed params.
- **Key symbols/config:** `.keyslots."2".kdf.*`, length delta `+2`.
- **Dependencies:** jq rewrite + hdr1 kill.
- **Integration role:** KDF parameter hygiene test for argon2i.
- **Risks:** Depends on baseline kdf object composition.
- **Study notes:** Name is historical; actual mutation targets argon2i + leftover params.

### `generate-luks2-pbkdf2-leftover-params-1.img.sh`
- **Purpose:** Same as previous but KDF set to `argon2id`.
- **Key symbols/config:** `.kdf.type="argon2id"` with extra `iterations/hash`.
- **Dependencies:** same as `-0`.
- **Integration role:** Variant coverage for both argon2 flavors.
- **Risks:** Same object-length assumption.
- **Study notes:** Pair with `-0` for flavor-specific parser behavior.

### `generate-luks2-segment-crypt-empty-encryption.img.sh`
- **Purpose:** Sets crypt segment encryption string to empty.
- **Key symbols/config:** `.segments."0".encryption = ""`.
- **Dependencies:** primary rewrite + secondary kill.
- **Integration role:** Mandatory-field content validation (empty string vs missing).
- **Risks:** Some implementations may treat empty as present but invalid differently.
- **Study notes:** Distinct from missing-field variant.

### `generate-luks2-segment-crypt-missing-encryption.img.sh`
- **Purpose:** Deletes crypt segment `encryption`.
- **Key symbols/config:** `del(.segments."0".encryption)`.
- **Dependencies:** standard primary mutation path.
- **Integration role:** Required-key presence validation.
- **Risks:** Check uses truthiness; explicit null vs absent might differ in parser.
- **Study notes:** Presence check counterpart to empty/wrong-type cases.

### `generate-luks2-segment-crypt-missing-ivoffset.img.sh`
- **Purpose:** Deletes `iv_tweak` from crypt segment.
- **Key symbols/config:** `del(.segments."0".iv_tweak)`.
- **Dependencies:** same scaffold.
- **Integration role:** Mandatory IV offset field validation.
- **Risks:** Field naming (`iv_tweak`) must match parser expectations exactly.
- **Study notes:** Required-field negative case.

### `generate-luks2-segment-crypt-missing-sectorsize.img.sh`
- **Purpose:** Deletes `sector_size` from crypt segment.
- **Key symbols/config:** `del(.segments."0".sector_size)`.
- **Dependencies:** same scaffold.
- **Integration role:** Sector-size presence validation.
- **Risks:** Some parsers may fallback to defaults; this detects strictness.
- **Study notes:** Completes missing-field set for crypt segment.

### `generate-luks2-segment-crypt-wrong-encryption.img.sh`
- **Purpose:** Sets `encryption` to object `{}` instead of string.
- **Key symbols/config:** `.segments."0".encryption = {}`.
- **Dependencies:** standard mutation path.
- **Integration role:** Type validation of encryption descriptor.
- **Risks:** Check condition is oddly written but still targets wrong-type injection.
- **Study notes:** Tests type system, not just allowed values.

### `generate-luks2-segment-crypt-wrong-ivoffset.img.sh`
- **Purpose:** Sets `iv_tweak` to non-numeric string `"dynamic"`.
- **Key symbols/config:** `.segments."0".iv_tweak = "dynamic"`.
- **Dependencies:** standard.
- **Integration role:** Numeric field format/type validation.
- **Risks:** Stringly-typed numeric fields are common parsing hazard.
- **Study notes:** Good for strict integer parsing checks.

### `generate-luks2-segment-crypt-wrong-sectorsize-0.img.sh`
- **Purpose:** Sets `sector_size` to invalid numeric `1023`.
- **Key symbols/config:** `.segments."0".sector_size = 1023`.
- **Dependencies:** standard.
- **Integration role:** Sector-size constraint validation (must be specific aligned values).
- **Risks:** Could pass type checks but fail domain checks.
- **Study notes:** Domain-invalid numeric case.

### `generate-luks2-segment-crypt-wrong-sectorsize-1.img.sh`
- **Purpose:** Sets `sector_size` to string `"4096"` instead of numeric type.
- **Key symbols/config:** `.segments."0".sector_size = "4096"`.
- **Dependencies:** standard.
- **Integration role:** Type mismatch for otherwise plausible value.
- **Risks:** Lenient parsers might coerce string to number.
- **Study notes:** Type-coercion trap case.

### `generate-luks2-segment-crypt-wrong-sectorsize-2.img.sh`
- **Purpose:** Sets `sector_size` to negative `-1024`.
- **Key symbols/config:** `.segments."0".sector_size = -1024`.
- **Dependencies:** standard.
- **Integration role:** Signedness/domain validation.
- **Risks:** Underflow if cast to unsigned without checks.
- **Study notes:** Negative-value robustness check.

### `generate-luks2-segment-missing-offset.img.sh`
- **Purpose:** Deletes segment `offset`.
- **Key symbols/config:** `del(.segments."0".offset)`.
- **Dependencies:** standard primary mutation path.
- **Integration role:** Mandatory segment positioning field presence.
- **Risks:** Downstream logic may assume offset always present.
- **Study notes:** Core schema integrity case.

### `generate-luks2-segment-missing-size.img.sh`
- **Purpose:** Deletes segment `size`.
- **Key symbols/config:** `del(.segments."0".size)`.
- **Dependencies:** standard.
- **Integration role:** Mandatory segment extent field presence.
- **Risks:** Some code may interpret missing as dynamic; policy-sensitive.
- **Study notes:** Pair with wrong-size variants.

### `generate-luks2-segment-missing-type.img.sh`
- **Purpose:** Deletes segment `type`.
- **Key symbols/config:** `del(.segments."0".type)`.
- **Dependencies:** standard.
- **Integration role:** Segment-dispatch discriminator presence test.
- **Risks:** Missing type can cause parser fallback/undefined behavior.
- **Study notes:** Important for extensible segment handling.

### `generate-luks2-segment-two.img.sh`
- **Purpose:** Adds second segment with custom type and makes segment0 fixed-size `512`.
- **Key symbols/config:** `.segments."1" = {type:"some", offset:..., size:"dynamic"}`.
- **Dependencies:** jq rewrite + primary mangle.
- **Integration role:** Multi-segment structure handling.
- **Risks:** Overlap/continuity not explicitly validated here.
- **Study notes:** Not purely invalid; exercises parser support for multiple segments.

### `generate-luks2-segment-unknown-type.img.sh`
- **Purpose:** Replaces segment0 with unknown type `some_type`, intended to be accepted.
- **Key symbols/config:** custom field `a_field:0`.
- **Dependencies:** standard path.
- **Integration role:** Forward-compatibility test for unknown segment types.
- **Risks:** Implementations that hardcode known types may reject.
- **Study notes:** Positive compatibility fixture amid mostly negative cases.

### `generate-luks2-segment-wrong-backup-key-0.img.sh`
- **Purpose:** Adds backup-like flagged segment under unusual key index.
- **Key symbols/config:** `.segments[(length+1)]`, `flags:["backup-x"]`.
- **Dependencies:** jq key computation and insertion.
- **Integration role:** Tests handling of irregular backup segment identification.
- **Risks:** Semantics rely on implementation-specific backup key rules.
- **Study notes:** References historical 32-bit bug context.

### `generate-luks2-segment-wrong-backup-key-1.img.sh`
- **Purpose:** Creates many segments and inserts huge-key segment `"268435472"` with backup-like flag.
- **Key symbols/config:** `range(1;65)` bulk segment creation; large sparse key.
- **Dependencies:** jq range/object assignment.
- **Integration role:** Stresses segment key parsing/index assumptions at scale.
- **Risks:** Integer parsing/ordering bugs, especially 32-bit boundaries.
- **Study notes:** Strong regression fixture for key-index handling.

### `generate-luks2-segment-wrong-flags-element.img.sh`
- **Purpose:** Sets `flags` array containing mixed types (`"hello"`, `1`).
- **Key symbols/config:** `.segments."0".flags = [ "hello", 1 ]`.
- **Dependencies:** standard.
- **Integration role:** Element-type validation for flags arrays.
- **Risks:** Parsers that only validate container type may miss bad element.
- **Study notes:** Granular array element schema test.

### `generate-luks2-segment-wrong-flags.img.sh`
- **Purpose:** Sets `flags` field to string instead of array.
- **Key symbols/config:** `.segments."0".flags = "hello"`.
- **Dependencies:** standard.
- **Integration role:** Container-type validation for optional flags.
- **Risks:** Loose parsers may normalize singleton to array.
- **Study notes:** Pair with mixed-element variant.

### `generate-luks2-segment-wrong-offset.img.sh`
- **Purpose:** Sets segment offset to negative string `"-42"`.
- **Key symbols/config:** `.segments."0".offset = "-42"`.
- **Dependencies:** standard.
- **Integration role:** Numeric-range and signedness validation for offset.
- **Risks:** String-to-integer conversion behavior varies.
- **Study notes:** Explicit negative offset fixture.

### `generate-luks2-segment-wrong-size-0.img.sh`
- **Purpose:** Sets segment size to numeric `4096` (type/value form differs from expected).
- **Key symbols/config:** `.segments."0".size = 4096`.
- **Dependencies:** standard.
- **Integration role:** Type policy validation for size field.
- **Risks:** May pass if parser accepts either numeric or numeric-string.
- **Study notes:** Compare with wrong-size-1/2 and uint64 cases.

### `generate-luks2-segment-wrong-size-1.img.sh`
- **Purpose:** Sets segment size to invalid string token `"automatic"`.
- **Key symbols/config:** `.segments."0".size = "automatic"`.
- **Dependencies:** standard.
- **Integration role:** Domain-value validation for symbolic size strings.
- **Risks:** If implementation supports aliases, behavior may differ.
- **Study notes:** Non-numeric string rejection case.

### `generate-luks2-segment-wrong-size-2.img.sh`
- **Purpose:** Sets segment size to unaligned string `"511"`.
- **Key symbols/config:** `.segments."0".size = "511"`.
- **Dependencies:** standard.
- **Integration role:** Sector-alignment constraint validation.
- **Risks:** Validators must check alignment after numeric parse.
- **Study notes:** Alignment-specific negative case.

### `generate-luks2-segment-wrong-type.img.sh`
- **Purpose:** Sets segment `type` to numeric `42`.
- **Key symbols/config:** `.segments."0".type = 42`.
- **Dependencies:** standard.
- **Integration role:** Segment discriminator type validation.
- **Risks:** Hard failure expected; any coercion would be suspicious.
- **Study notes:** Canonical wrong-type field case.

### `generate-luks2-uint64-max-segment-size.img.sh`
- **Purpose:** Sets size to `UINT64_MAX-511` (aligned) to test near-max boundary.
- **Key symbols/config:** `"18446744073709551104"`.
- **Dependencies:** primary JSON mutation + secondary kill.
- **Integration role:** Large-but-representable boundary validation.
- **Risks:** Arithmetic on this value can overflow in intermediate operations.
- **Study notes:** Distinguishes max-safe from overflow cases.

### `generate-luks2-uint64-overflow-segment-size.img.sh`
- **Purpose:** Sets size to `UINT64_MAX+1`.
- **Key symbols/config:** `"18446744073709551616"`.
- **Dependencies:** standard.
- **Integration role:** Unsigned overflow rejection case.
- **Risks:** Parsers using big-int libs may accept unless explicit bounds enforced.
- **Study notes:** Direct overflow sentinel value.

### `generate-luks2-uint64-signed-segment-size.img.sh`
- **Purpose:** Sets size to negative string `"-512"`.
- **Key symbols/config:** comment notes signed/overflow context.
- **Dependencies:** standard.
- **Integration role:** Signedness validation for size.
- **Risks:** Could be misinterpreted if parser casts through signed path then reuses unsigned.
- **Study notes:** Completes boundary trio (max, overflow, signed-negative).

### `lib.sh`
- **Purpose:** Shared harness for all generators: prepares temp files, edits JSON/bin headers, recomputes checksum fields, writes metadata back, and verifies fixture expectations.
- **Important symbols/config:**  
  - Size constants: `LUKS2_HDR_SIZE*`, `LUKS2_BIN_HDR_SIZE`, `LUKS2_JSON_SIZE`.  
  - Checksum field location: `LUKS2_BIN_HDR_CHKS_OFFSET=0x1C0`, `..._LENGTH=64`.  
  - Core helpers: `lib_prepare`, `lib_cleanup`, `lib_mangle_json_hdr0/1`, `lib_mangle_json_hdr0_kill_hdr1`, `lib_hdr*_killed`, `lib_hdr*_checksum`.
- **Dependencies:** `dd`, `jq`, `sed`, `truncate`, `sha256sum`, `xxd`, `head`, shell arithmetic/string ops.
- **Integration role:** Central abstraction layer that makes each generator a small “mutation + assertion” script; all fixture semantics depend on this file.
- **Risks:**  
  - `_jq` strips trailing NULs before parsing; can mask byte-level conditions unless tests inspect raw bytes separately.  
  - `lib_hdr*_checksum` compares against cached `CHKS*` variables, not recomputed live area hash in-place, so semantics are “expected field bytes” not full integrity proof.  
  - Heavy use of numeric strings in JSON can hide type-policy mismatches.
- **Study notes:** Read this first when debugging any generator; nearly all behavior (offset math, write locations, checksum handling) is defined here.

