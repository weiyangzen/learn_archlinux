# Research: sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_timing.dict

Source group: `group-008262-735ff3b8e556`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_json.c`
- **Purpose**: LibFuzzer entrypoint for exercising JSON I/O log metadata parsing via `iolog_parse_loginfo_json`.
- **Important symbols/config**:
  - `LLVMFuzzerTestOneInput`: main fuzz harness.
  - `open_data(...)`: uses `fmemopen` when available, otherwise writes input to an unlinked temp file and reopens as `FILE *`.
  - `fuzz_conversation(...)`: suppresses interactive prompting; rejects prompt-style messages.
  - Initializes `eventlog` fields (`runuid`, `rungid`, `exit_value`) to sentinel values before parse.
  - `SUDO_FUZZ_VERBOSE` gate controls whether warning conversation is overridden.
- **Dependencies**:
  - sudo internals: `sudo_warn_set_conversation`, `iolog_parse_loginfo_json`, `eventlog_free`, `initprogname`.
  - libc/POSIX: `fmemopen` or `mkstemp`/`write`/`lseek`/`fdopen`.
- **Integration role**: Regression fuzz target under `lib/iolog`; validates parser robustness against arbitrary `log.json`-like bytes without requiring full sudo runtime.
- **Risks/observations**:
  - Fallback temp-file path uses `/tmp`; behavior depends on filesystem semantics and permissions.
  - `write()` result stored in `size_t` (`nwritten`) though `write` returns `ssize_t`; comparison works for success cases but type choice is not ideal.
- **Study notes**:
  - Pattern is reusable across other sudo fuzzers: deterministic harness + conversation suppression + minimal object init.
  - Good place to inspect parser error-handling paths and memory safety around partially initialized `eventlog`.

---

### `sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_json.dict`
- **Purpose**: LibFuzzer dictionary tokens for JSON log-info keys to improve corpus mutation quality.
- **Important symbols/config**:
  - Contains quoted JSON field names (`"command"`, `"runargv"`, `"timestamp"`, etc.).
- **Dependencies**:
  - Consumed by fuzzing engine/tooling, not by runtime code.
- **Integration role**: Speeds discovery of syntactically plausible JSON inputs for `fuzz_iolog_json.c`.
- **Risks/observations**:
  - Last token appears malformed: `"\"ttyname\"""` (extra trailing quote), which may reduce dictionary usefulness or cause parser/tool warnings depending on fuzzer parser strictness.
- **Study notes**:
  - Token list hints expected schema fields in sudo’s JSON I/O log metadata format.

---

### `sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_legacy.c`
- **Purpose**: LibFuzzer harness for legacy (non-JSON) I/O log info parser via `iolog_parse_loginfo_legacy`.
- **Important symbols/config**:
  - Same structural pattern as JSON harness: `LLVMFuzzerTestOneInput`, `open_data`, `fuzz_conversation`.
  - Initializes `eventlog` sentinel values (`runuid`, `rungid`) before parse.
  - Uses `"fuzz.legacy"` as source name when parsing.
- **Dependencies**:
  - sudo internals: `iolog_parse_loginfo_legacy`, `eventlog_free`, conversation hook APIs.
  - libc/POSIX temp-file fallback same as JSON harness.
- **Integration role**: Coverage for backward-compatible parser paths that may be less frequently exercised in normal modern deployments.
- **Risks/observations**:
  - Same `write()` return-type caveat (`size_t` vs `ssize_t`) in fallback path.
  - Legacy format parsers can have delimiter/field-count edge cases; this harness is critical for those.
- **Study notes**:
  - Compare with JSON harness to identify shared helper opportunities and parser-specific initialization requirements.

---

### `sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_legacy.dict`
- **Purpose**: Dictionary for legacy I/O log info lines (colon-delimited header + cwd + command line).
- **Important symbols/config**:
  - Seed values for users/groups, tty paths, directories, and command examples.
- **Dependencies**:
  - Fuzzer-side artifact only.
- **Integration role**: Guides mutations toward plausible legacy records, improving parser path depth.
- **Risks/observations**:
  - Command/path tokens are platform-leaning and may bias corpus; still acceptable for structure discovery.
- **Study notes**:
  - Header comments succinctly document legacy file layout and are useful for reconstructing format expectations.

---

### `sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_timing.c`
- **Purpose**: Fuzz harness for timing-file parser (`iolog_read_timing_record`) used in multi-file I/O log directories.
- **Important symbols/config**:
  - `LLVMFuzzerTestOneInput` creates temp log dir (`mkdtemp`), writes fuzz data as `timing`, opens via `iolog_open(..., IOFD_TIMING, "r")`.
  - Iteratively parses until nonzero return from `iolog_read_timing_record`.
  - `struct iolog_file iolog_file = { true };` initializes object with first field true (exact field name not visible here).
  - `closure.decimal = "."` sets decimal separator expectation.
  - Includes local stub `iolog_swapids(bool)` returning `false` to satisfy linkage for this standalone target.
- **Dependencies**:
  - sudo iolog APIs: `iolog_open`, `iolog_read_timing_record`, `iolog_close`.
  - POSIX FS APIs: `mkdtemp`, `openat`, `unlinkat`, `rmdir`.
- **Integration role**: Exercises parser behavior in realistic directory-based iolog layout rather than single `FILE *`.
- **Risks/observations**:
  - Uses real `/tmp` directory and file operations; potential nondeterminism from environment/filesystem behavior.
  - `write(...) != size` abort path is correct, but parser loop relies on return convention; malformed records could still stress infinite-loop risks if parser contract regresses.
  - Stubbed `iolog_swapids` may mask behaviors tied to privilege-swapping paths.
- **Study notes**:
  - Good target for validating cleanup correctness under many failure branches (`goto cleanup` paths).
  - Dictionary pairing is important here due to line-oriented grammar and signal token space.

---

### `sources/base-system/sudo/lib/iolog/regress/fuzz/fuzz_iolog_timing.dict`
- **Purpose**: Dictionary for timing-record grammar and signal fields.
- **Important symbols/config**:
  - Comments describe record-type layouts (`[0-4]`, `5`, `7` formats).
  - Includes many signal abbreviations and numeric strings `0`–`32`.
- **Dependencies**:
  - Fuzzer input-generation artifact only.
- **Integration role**: Helps fuzzer build syntactically meaningful timing lines (event type, sleep time, payload fields).
- **Risks/observations**:
  - Duplicate tokens (`"CONT"`, `"STOP"`, `"TSTP"`, `"TTIN"`, `"TTOU"`) are harmless but redundant.
- **Study notes**:
  - Implicitly documents accepted signal-name vocabulary for timing parser; useful for parser conformance tests beyond fuzzing.

