# Research: sources/base-system/util-linux/tests/expected/uuid/uuid_parser

Source group: `group-009384-47ef481f743d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/uuid/namespace`
- **Purpose**: Golden output for namespace-template lookup behavior in UUID code paths.
- **Important symbols/config**: `uuid_get_template` inputs `dns`, `url`, `oid`, `x500` must map to RFC namespace UUID constants; `NULL`, empty string, and `unknown` must return `NULL`.
- **Dependencies**: UUID template lookup helper and string-to-namespace mapping table.
- **Integration role**: Guards compatibility of name-based UUID generation setup (v3/v5 workflows depend on correct namespace IDs).
- **Risks**: Alias/name handling regressions (case sensitivity, empty input handling) could silently produce wrong name-based UUIDs.
- **Study notes**: The constants shown are the canonical namespace IDs; this file is a strict behavioral contract for lookup edge cases.

### `sources/base-system/util-linux/tests/expected/uuid/oids`
- **Purpose**: Golden UUID outputs for deterministic name-based generation vectors (likely OID/namespace test vectors).
- **Important symbols/config**: Four fixed UUID results; stability indicates hash+namespace algorithm correctness.
- **Dependencies**: Name-based UUID implementation (MD5/SHA-1 variants), namespace parsing, byte-order normalization.
- **Integration role**: Detects regressions in deterministic generation logic and cross-platform reproducibility.
- **Risks**: Endianness or hashing changes can alter outputs while still “looking valid,” breaking interoperability.
- **Study notes**: Treat these as canonical vectors; if changed, verify against spec/test-vector sources before accepting.

### `sources/base-system/util-linux/tests/expected/uuid/time`
- **Purpose**: Validates `uuidparse`-style timestamp extraction for time-carrying UUID versions.
- **Important symbols/config**: Variants/types shown: `time-based` (v1), `time-v6`, `time-v7`; v7 rounds to millisecond precision (`123000` usec here).
- **Dependencies**: Timestamp decode logic for Gregorian epoch UUIDs (v1/v6) and Unix-epoch millisecond layout (v7).
- **Integration role**: Ensures CLI/library date rendering is correct and version-aware.
- **Risks**: Precision/epoch conversion bugs, timezone formatting drift, microsecond handling inconsistencies.
- **Study notes**: The expected precision difference between v1/v6 and v7 is intentional and should not be “normalized away.”

### `sources/base-system/util-linux/tests/expected/uuid/uuid_parser`
- **Purpose**: Acceptance/rejection matrix for UUID text parser validation.
- **Important symbols/config**: Validates lowercase/uppercase acceptance, exact length/hyphen placement, hex-only charset, boundary values (`000...0`, `ffff...f`), and `return value: 0`.
- **Dependencies**: UUID string parser and validator functions.
- **Integration role**: Protects CLI and library consumers from malformed input acceptance.
- **Risks**: Parser permissiveness regressions can introduce bad data; over-strictness can break real-world uppercase/mixed input.
- **Study notes**: Negative cases are structurally diverse; useful as minimal fuzz-baseline for syntax validation.

### `sources/base-system/util-linux/tests/expected/uuid/uuidd`
- **Purpose**: Expected behavior checks for `uuidd` daemon-backed generation modes.
- **Important symbols/config**: Options `-t/--time`, `-r/--random`, and batching (`-r -n 65`) all return success; daemon lifecycle ends with “Killed uuidd running at pid <num>.”
- **Dependencies**: Running `uuidd` service/IPC path, option parser, daemon process management.
- **Integration role**: Verifies client/daemon command path and multi-request handling.
- **Risks**: Environment sensitivity (PID handling, daemon startup timing, IPC availability) can cause flaky tests.
- **Study notes**: `<num>` placeholder indicates output normalization for nondeterministic PID.

### `sources/base-system/util-linux/tests/expected/uuid/uuidgen`
- **Purpose**: Smoke/compatibility expectations for `uuidgen` option variants.
- **Important symbols/config**: Short/long options for random/time/v6/v7 (`-r/-t/-6/-7` and `--random/--time/--time-v6/--time-v7`) each report two successful return values.
- **Dependencies**: CLI option parsing, generator backend selection, repeat invocation consistency.
- **Integration role**: Confirms both legacy and explicit modern flags are wired and operational.
- **Risks**: Option alias drift or partial support across builds can break scripts.
- **Study notes**: “0 and 0” suggests two invocations per option (likely generation + validation path).

### `sources/base-system/util-linux/tests/expected/uuid/uuidparse`
- **Purpose**: Comprehensive golden table for UUID variant/type classification and timestamp decoding.
- **Important symbols/config**: Variant labels (`NCS`, `DCE`, `Microsoft`, `other`), type labels (`DCE`, `name-based`, `random`, `sha1-based`, `time-v6`, `vendor`, `unknown`), timestamp rendering, invalid-input handling.
- **Dependencies**: Bitfield extraction for variant/version, type mapping table, time decode/format functions, invalid-input fallback path.
- **Integration role**: Primary correctness contract for `uuidparse` output semantics and backward-compatible formatting.
- **Risks**: Misclassification from bitmask bugs, evolving UUID version support (e.g., v7/v8 semantics), formatting drift that breaks downstream parsers.
- **Study notes**: Includes edge anchors (nil-like patterns, RFC examples, historical/future timestamps) that make it a high-value regression reference.

