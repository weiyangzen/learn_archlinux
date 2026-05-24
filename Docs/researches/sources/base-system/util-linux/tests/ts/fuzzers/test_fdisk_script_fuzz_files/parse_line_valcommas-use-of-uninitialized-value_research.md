# Research: sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/parse_line_valcommas-use-of-uninitialized-value

Source group: `group-009431-717535b43ad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/crash-8ae1c667bed4b4b864f62e78cded81d5083177eb`
- **Purpose**: Minimal crash-regression seed for libfdisk script parsing (`Id=t\xce]`), targeting backward-compatible `Id=` handling.
- **Important symbols/configuration**: Reaches `fdisk_script_read_file()` → `fdisk_script_read_line()` → `fdisk_script_read_buffer()`; because `=` exists, dispatch is `parse_line_nameval()`. `Id=` is parsed via `fdisk_label_advparse_parttype(..., FDISK_SCRIPT_PARTTYPE_PARSE_FLAGS)`.
- **Dependencies**: Used by `tests/ts/fuzzers/test_fdisk_script_fuzz`, which runs helper `TS_HELPER_LIBFDISK_SCRIPT_FUZZ` with ASAN preload support and `-max_total_time=10`.
- **Integration role**: Corpus entry for parser robustness around invalid/non-ASCII partition type strings.
- **Risks**: Non-ASCII byte in type token may stress string/token assumptions; no newline exercises EOF line termination path.
- **Study notes**: Good probe for type parser error-return hygiene (`-EINVAL`) and object cleanup after failed type parse.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/crash-d216dfd17039a189c3858d78fbcf588695439b3b`
- **Purpose**: Tiny malformed input (`0z`) to exercise numeric-token parsing failure paths.
- **Important symbols/configuration**: No `=`, so dispatch is `parse_line_valcommas()`; first item goes through `parse_start_value()`.
- **Dependencies**: Same fuzz harness and helper binary (`test_fdisk_script_fuzz`) built from `libfdisk/src/script.c` with `-DFUZZ_TARGET`.
- **Integration role**: Ensures short invalid scalar inputs do not crash and are rejected consistently.
- **Risks**: Ambiguous alnum token may trigger edge behavior in size/start parsing routines and unit handling.
- **Study notes**: Useful for checking loop progress safety (`if (begin == p) p++;`) against tiny invalid tokens.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/github-1015-1`
- **Purpose**: Regression seed tied to an issue (`github-1015`) with mixed punctuation and binary bytes (`:111=\xff\xff\x7f\xff\x10\x001`).
- **Important symbols/configuration**: Contains `=`, so `parse_line_nameval()` path. Also exercises device-prefix split logic around `:` before name/value parsing.
- **Dependencies**: Consumed by fuzzer target `LLVMFuzzerTestOneInput` in `script.c`, which writes raw bytes then re-reads via stdio.
- **Integration role**: Tests binary-contaminated name/value line handling in a parser built around C strings.
- **Risks**: Embedded `\x00` is especially relevant because downstream string functions (`strchr`, token scanners) can truncate logical input view.
- **Study notes**: Strong candidate for validating assumptions about “text line” invariants when fuzz input is arbitrary bytes.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/github-1015-2`
- **Purpose**: Multi-line regression seed (`:=0M` then `,`) to stress format dispatch and line-to-line parser state.
- **Important symbols/configuration**: First line has `=` (`parse_line_nameval()`), second line lacks `=` (`parse_line_valcommas()`), so both parse modes are exercised in one file.
- **Dependencies**: `fdisk_script_read_file()` iterative line reader; partition table state persists across lines.
- **Integration role**: Verifies parser resilience when malformed name/value and comma-value syntaxes are mixed.
- **Risks**: Empty/degenerate key patterns (`:=`) plus follow-up comma-only line can expose state carryover bugs or default-handling mistakes.
- **Study notes**: Good seed for studying transitions between parser modes within one script instance.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/oss-fuzz-24589`
- **Purpose**: OSS-Fuzz-derived reproducer (`device:\xff` and `- `) targeting malformed line parsing.
- **Important symbols/configuration**: No `=` on shown lines, so `parse_line_valcommas()` path; second line begins with `-`, which is meaningful in bootable contexts but here appears positionally ambiguous.
- **Dependencies**: Same TS fuzz harness and libfdisk script parser stack.
- **Integration role**: Regression coverage for parser behavior under invalid bytes plus odd token placement across multiple lines.
- **Risks**: Invalid byte + colon-prefixed token may trigger unusual start/size parse failures; second-line `-` can test token interpretation mismatch.
- **Study notes**: Useful for checking error isolation per line (rejecting bad line without corrupting parser state).

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/oss-fuzz-24861`
- **Purpose**: OSS-Fuzz reproducer for repeated `name=` fields with trailing invalid byte (`name=;name=\xff`).
- **Important symbols/configuration**: `parse_line_nameval()` handles `name=` via `next_string()` then `unhexmangle_string()`; repeated field behavior matters because code frees and reassigns `pa->name`.
- **Dependencies**: Relies on libfdisk partition object lifecycle (`fdisk_new_partition`, field replacement, unref on exit).
- **Integration role**: Exercises repeated-key overwrite semantics and robustness of name decoding.
- **Risks**: Reassignment with malformed tail bytes can expose memory/lifetime mistakes or decoder edge cases.
- **Study notes**: High-value seed for auditing repeated-field overwrite safety and final partition object validity before table insertion.

### FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_fdisk_script_fuzz_files/parse_line_valcommas-use-of-uninitialized-value`
- **Purpose**: Targeted regression seed for an explicitly named bug class (use of uninitialized value) in comma-value parser.
- **Important symbols/configuration**: Input `,-` forces `parse_line_valcommas()` with sparse positional fields and boot-marker-like token.
- **Dependencies**: Touches default-follow logic (`fdisk_partition_*_follow_default`) and item-index progression in `parse_line_valcommas()`.
- **Integration role**: Sentinel file to prevent reintroduction of uninitialized-read behavior in sparse/degenerate comma format.
- **Risks**: Empty first field plus symbol token can push parser into partially initialized partition state if guards regress.
- **Study notes**: Key regression artifact for sanitizer-focused CI; should remain in corpus even if parser logic is refactored.

