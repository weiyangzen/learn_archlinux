# Research: sources/base-system/systemd/test/fuzz/fuzz-journal-remote/crash-source-realtime-ts

Source group: `group-008918-286bdad1f230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/crash-nul-in-field-name`
- **Purpose:** Crash-repro seed targeting field-name parsing with embedded NUL/control bytes.
- **Important symbols/configuration:** Mutated keys like `__MOf3f...`, `S\0...\0CILITY`, corrupted `__CURSOR`, plus normal journal keys (`__REALTIME_TIMESTAMP`, `_SOURCE_REALTIME_TIMESTAMP`, `MESSAGE`, `DATA`).
- **Dependencies:** Consumed by the `fuzz-journal-remote` harness and whichever parser reads journal-export style `KEY=VALUE` records.
- **Integration role:** Regression corpus entry to ensure malformed field names do not crash remote-journal ingestion.
- **Risks exposed:** Invalid-key validation gaps, parser state corruption between records, possible out-of-bounds/string-termination bugs.
- **Study notes:** Diff against `sample.txt` to isolate key-name corruption as the main trigger.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/crash-source-realtime-ts`
- **Purpose:** Crash-repro seed focused on `_SOURCE_REALTIME_TIMESTAMP` and timestamp-line corruption.
- **Important symbols/configuration:** Duplicated/overlapped headers, malformed keys (`__REALTIME_REALTIME_TIMESTAMP`, `__1ONOTONIC_TIMESTAMP`, `__REALTIME_TKMESTAMP`), NUL-filled spans, truncated values (`00000`).
- **Dependencies:** Same journal-remote text parser path as other fuzz seeds.
- **Integration role:** Validates robustness when timestamp fields are malformed but mixed with otherwise plausible records.
- **Risks exposed:** Numeric parse failures, integer boundary handling, resynchronization failure after partial/garbled lines.
- **Study notes:** Strong candidate for testing “continue after bad field” semantics vs hard-fail behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/invalid-ts.txt`
- **Purpose:** General invalid-timestamp corpus input with multiple structural corruptions.
- **Important symbols/configuration:** Broken timestamp keys (`__REALTIME_TIME[TAMP`), damaged cursor lines, binary contamination inside `DATA`, partial key truncation (`_SOURCE_REANSPORT...`).
- **Dependencies:** Parsed as line-oriented journal export in fuzz harness.
- **Integration role:** Broad malformed-input seed, not a single-bug reproducer.
- **Risks exposed:** Misclassification of invalid metadata as valid, parser desync across record boundaries, undefined behavior on mixed binary/text.
- **Study notes:** Useful for validating error reporting granularity (which field failed first).

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-21122`
- **Purpose:** OSS-Fuzz artifact stressing huge payload and malformed key/value structure.
- **Important symbols/configuration:** Extremely long `MESSAGE` blocks (`aaaa...`), sparse/misaligned assignments, binary/control-byte fragments.
- **Dependencies:** Fuzz harness plus allocator behavior (large line buffers/pathological tokenization).
- **Integration role:** High-volume stress seed for memory/performance and parser state-machine hardening.
- **Risks exposed:** OOM/CPU blowups, quadratic parsing behavior, unchecked buffer growth, timeout risks.
- **Study notes:** Good for profiling parse-time and memory caps under adversarial but line-based input.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-25353`
- **Purpose:** Minimal truncated OSS-Fuzz reproducer.
- **Important symbols/configuration:** Only `__REALTIME_TIMESTAMP=1` followed by non-text bytes.
- **Dependencies:** EOF handling in line parser.
- **Integration role:** Tiny regression seed for short-input and abrupt-termination handling.
- **Risks exposed:** Null deref/assumptions about required follow-up fields, incomplete-line handling bugs.
- **Study notes:** Useful as a “minimum crashing input” baseline for reduction checks.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-28817`
- **Purpose:** OSS-Fuzz seed with fragmented repeated chunks and key corruption.
- **Important symbols/configuration:** Partial keys (`...ALTIME_TIMESTAMP`), repeated `RMB=`/`B=` patterns, interleaved binary bytes.
- **Dependencies:** Parser recovery logic after invalid lines.
- **Integration role:** Exercises resync behavior when records are heavily fragmented and noisy.
- **Risks exposed:** Infinite loops on malformed delimiters, stale state reuse across fragments.
- **Study notes:** Track whether parser advances input pointer on every invalid-token path.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-385221809`
- **Purpose:** Large OSS-Fuzz reproducer combining repeated timestamp fields and massive payload runs.
- **Important symbols/configuration:** Repeated `_SOURCE_REALTIME_TIMESTAMP`, malformed variants (`_SOURCE_REAL?IME_TIMESTAMP`), extreme values (`4294967424`, huge `__MONOTONIC_TIMESTAMP`), very long `v...` messages.
- **Dependencies:** Integer parsing, bounds checks, and large-input memory management in parser.
- **Integration role:** Deep stress/regression seed for overflow, duplicate-field policy, and long-message handling.
- **Risks exposed:** Integer overflow/truncation, inconsistent duplicate-field resolution, denial-of-service via giant fields.
- **Study notes:** Prioritize sanitizer + UBSan runs around numeric conversions and message length accounting.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-8658`
- **Purpose:** Near-empty/binary-only OSS-Fuzz seed.
- **Important symbols/configuration:** Essentially whitespace + NUL bytes, no valid key/value pairs.
- **Dependencies:** Parser entry-path robustness for empty or non-conforming input.
- **Integration role:** Guardrail case for “no records present” behavior.
- **Risks exposed:** Uninitialized state usage, assumptions that at least one valid field exists.
- **Study notes:** Verify deterministic return code and no spurious record emission.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-8659`
- **Purpose:** OSS-Fuzz large-message corruption case similar to 21122 but with different splice points.
- **Important symbols/configuration:** Oversized `MESSAGE`, malformed embedded `__MONOTONI...`, trailing broken cursor/timestamp/data fragments.
- **Dependencies:** Same large-buffer and tokenization paths.
- **Integration role:** Corpus diversity for long-input parser stability and boundary conditions.
- **Risks exposed:** Parser confusion when valid-looking field names appear inside payload text; memory/time amplification.
- **Study notes:** Compare crash signatures with 21122 to identify shared root cause vs distinct bug classes.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-8686`
- **Purpose:** Small malformed input with mostly whitespace fields.
- **Important symbols/configuration:** `__REALTIME_TIMESTAMP=  6`, blank-ish `SYSLOG_IDENTIFIER`, Unicode space-like character in `MESSAGE`, sparse `SYSLOG_PID`.
- **Dependencies:** Whitespace trimming and UTF-8 handling in key/value parsing.
- **Integration role:** Edge-case seed for low-entropy but syntactically ambiguous records.
- **Risks exposed:** Incorrect normalization of whitespace-only values; Unicode/control handling inconsistencies.
- **Study notes:** Check whether empty-but-present fields are accepted, dropped, or treated as errors.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/oss-fuzz-9341`
- **Purpose:** OSS-Fuzz seed for malformed header + tab-heavy payload.
- **Important symbols/configuration:** Keyless `=` lines, short timestamp (`40954`), huge tab sequence in `MESSAGE`, trailing binary corruption.
- **Dependencies:** Handling of abnormal whitespace and malformed leading fields.
- **Integration role:** Tests parser resilience to degenerate formatting and mixed binary suffixes.
- **Risks exposed:** Excessive scan costs on long whitespace runs, bad-field recovery errors.
- **Study notes:** Useful to benchmark worst-case tokenizer behavior on tab-dense lines.

### `sources/base-system/systemd/test/fuzz/fuzz-journal-remote/sample.txt`
- **Purpose:** Baseline “mostly valid” journal-export sample used as seed/reference.
- **Important symbols/configuration:** Canonical keys: `__CURSOR`, `__REALTIME_TIMESTAMP`, `__MONOTONIC_TIMESTAMP`, `_BOOT_ID`, `_TRANSPORT`, `PRIORITY`, `SYSLOG_*`, `_UID/_GID`, `_SOURCE_REALTIME_TIMESTAMP`, `DATA`.
- **Dependencies:** Defines expected field vocabulary/format that mutated crash seeds deviate from.
- **Integration role:** Control input for parser correctness and for mutation-based fuzzing starting points.
- **Risks exposed:** Low direct risk; mainly a normalization anchor.
- **Study notes:** Best reference file for constructing minimized repros and checking semantic drift in parser behavior.

