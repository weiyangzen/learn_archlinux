# Research: sources/base-system/systemd/test/fuzz/fuzz-bootspec/crash-json-dispatch

Source group: `group-008903-3cca36638717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-bootspec/crash-autoentry`
- **Purpose:** Fuzz regression seed targeting a crash path around auto-selected default boot entry handling.
- **Important symbols/configuration:** JSON object with `config`, `entries`, `loader`; `config` includes commented `default` directives; `loader` contains one valid entry filename plus one heavily corrupted/truncated string.
- **Dependencies:** Consumed by the `fuzz-bootspec` harness and the bootspec parser/dispatcher logic in systemd tests.
- **Integration role:** Exercises transition from parsed BLS entries to loader-default resolution and auto-entry matching (`*-` style comments and firmware-setup alias).
- **Risks surfaced:** Corrupted `loader` string can trigger unchecked assumptions (string length, encoding, filename normalization, pointer math) after otherwise valid entry parsing.
- **Study notes:** Compare behavior against `sample1` to isolate crash trigger to `loader` handling, not base entry parsing.

### `sources/base-system/systemd/test/fuzz/fuzz-bootspec/crash-empty-value`
- **Purpose:** Fuzz input for crash conditions involving malformed keys/values and broken token boundaries in bootspec text payloads.
- **Important symbols/configuration:** Invalid key spellings (`versio'`, `arcetithcure`), quote/escape corruption, duplicated/conflicting entry names, truncated paths, malformed `resume=` value.
- **Dependencies:** Bootspec entry line parser, key-value tokenizer, architecture list handling, and JSON-to-entry ingestion in fuzz harness.
- **Integration role:** Forces parser to process mixed-valid/mixed-invalid entry records and continue across multiple corrupted entries.
- **Risks surfaced:** Empty or malformed values may cause null dereference, stale-state reuse between lines, or incorrect field overwrite when duplicate keys/files appear.
- **Study notes:** Useful for validating strict key validation and “reject line but continue file” behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-bootspec/crash-json-dispatch`
- **Purpose:** Crash seed focused on JSON dispatch/deserialization robustness before bootspec semantic parsing.
- **Important symbols/configuration:** Broken JSON-like structure with malformed escapes (`\\\\...`, `null` fragments), corrupted numeric/text fields (`timeout ,3`), and heavily damaged entry payload.
- **Dependencies:** Fuzz harness JSON decoder plus downstream bootspec parser called conditionally on decode success.
- **Integration role:** Tests boundary between transport/container parsing (JSON) and domain parsing (bootspec lines).
- **Risks surfaced:** Partial decode states and escape handling bugs can produce inconsistent buffers or unterminated strings passed downstream.
- **Study notes:** Distinguish failures in JSON ingestion vs bootspec logic by instrumenting early decode error paths.

### `sources/base-system/systemd/test/fuzz/fuzz-bootspec/oss-fuzz-53578`
- **Purpose:** Minimal reproducer from OSS-Fuzz issue 53578.
- **Important symbols/configuration:** `{"config":"default @saved","loader":[""]}`; empty loader element with special default token in config.
- **Dependencies:** Default-selection parser (`@saved`) and loader entry resolution.
- **Integration role:** Pinpoints a tiny input that reaches problematic logic with almost no entry context.
- **Risks surfaced:** Empty-string loader items may bypass non-empty checks and break default fallback logic.
- **Study notes:** High value for regression tests because it minimizes noise and is easy to bisect.

### `sources/base-system/systemd/test/fuzz/fuzz-bootspec/sample1`
- **Purpose:** Baseline “mostly valid” corpus sample for normal parser coverage.
- **Important symbols/configuration:** Rich `config`, three `entries`, multiple boot keys (`title`, `version`, `machine-id`, `linux`, `initrd`, `efi`, `options`, `devicetree`, `devicetree-overlay`, repeated `architecture`), and `loader` list including firmware-setup alias.
- **Dependencies:** Full bootspec field parsers plus loader selection logic and architecture/devicetree handling.
- **Integration role:** Reference input used to exercise standard successful parsing and canonical field extraction.
- **Risks surfaced:** Mixed valid/quirky data (e.g., machine-id mismatch between entries and loader names) tests resilience of cross-reference assumptions.
- **Study notes:** Treat as control case when validating parser hardening against the crash seeds above.

### `sources/base-system/systemd/test/fuzz/fuzz-bootspec/sanitizer-overload`
- **Purpose:** Minimal sanitizer-oriented fuzz seed, likely to stress extremely short-path handling.
- **Important symbols/configuration:** Only `{"loader":[""]}`; no `config`/`entries`.
- **Dependencies:** Loader-array parser and defensive defaults when optional sections are absent.
- **Integration role:** Ensures harness and parser tolerate degenerate but syntactically valid top-level objects.
- **Risks surfaced:** Missing-section assumptions and empty element dereference in loader iteration.
- **Study notes:** Good canary for ASan/UBSan regressions tied to initialization and null/empty checks.

