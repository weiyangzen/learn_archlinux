# Research: sources/base-system/systemd/src/fuzz/fuzz-bootspec.options

Source group: `group-008641-c30e18f0b3a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/fuzz/fuzz-bootspec-gen.py`
- **Purpose:** Helper generator for `fuzz-bootspec`; builds a JSON corpus object containing boot loader config, entry files, and loader entries.
- **Important symbols/config:** Reads `sys.argv[1]` as plain text config; `sys.argv[2]` as UTF-16LE NUL-separated loader text; remaining argv as entry files stored as `(basename, file_contents)`.
- **Dependencies:** Python stdlib `json`, `sys`, `pathlib.Path`.
- **Integration role:** Produces structured input expected by `fuzz-bootspec.c` dispatch fields: `"config"`, `"entries"`, `"loader"`.
- **Risks:** Assumes strict argument order and encoding; no error handling on file read/decode failures.
- **Study notes:** Useful for seeding deterministic repro cases for bootspec parser/augment paths.

### `sources/base-system/systemd/src/fuzz/fuzz-bootspec.c`
- **Purpose:** Fuzzer for boot spec parsing/finalization/output paths via JSON-driven multi-part input.
- **Important symbols/config:** `json_dispatch_config`, `json_dispatch_entries`, `json_dispatch_loader`; `data_dispatch[]`; `outside_size_range(...,65536)`; optional `SYSTEMD_FUZZ_OUTPUT` to suppress stdout.
- **Dependencies:** `sd-json`, `bootspec`, `escape` (`cunescape`), env/fd helpers, `fuzz.h`.
- **Integration role:** Exercises loader conf read, type1 entry parsing, loader augmentation, finalize/select logic, and both compact/pretty JSON boot entry output.
- **Risks:** Heavy assertion use (`assert_se`) can turn internal errors into aborts; entry raw data relies on relaxed unescaping including NUL.
- **Study notes:** Input schema contract is explicit in `data_dispatch`; corpus quality depends on valid JSON object with those keys.

### `sources/base-system/systemd/src/fuzz/fuzz-bootspec.options`
- **Purpose:** LibFuzzer config.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** Consumed by fuzzing harness tooling.
- **Integration role:** Aligns with C-side size gate in `fuzz-bootspec.c`.
- **Risks:** None obvious; consistent cap reduces oversized-case churn.
- **Study notes:** Keep synced with runtime `outside_size_range` checks.

### `sources/base-system/systemd/src/fuzz/fuzz-bus-label.c`
- **Purpose:** Fuzzes bus label escape/unescape roundtrip primitives.
- **Important symbols/config:** `bus_label_unescape_n`, `bus_label_escape`, asserts non-NULL outputs.
- **Dependencies:** `bus-label.h`, allocator/log fuzz setup.
- **Integration role:** Targets D-Bus-ish label transformation robustness.
- **Risks:** No semantic equivalence check, only non-crash allocation behavior.
- **Study notes:** Minimal harness; good candidate for stronger invariants if desired.

### `sources/base-system/systemd/src/fuzz/fuzz-calendarspec.c`
- **Purpose:** Fuzzes calendar spec parse/serialize/reparse and next-occurrence computation.
- **Important symbols/config:** `calendar_spec_from_string`, `calendar_spec_valid`, `calendar_spec_to_string`, `calendar_spec_next_usec`; uses trailing bytes after first NUL as `usecs` input.
- **Dependencies:** `calendarspec`, `time-util`, string/log helpers.
- **Integration role:** Exercises parser plus iterative scheduler behavior (20 steps).
- **Risks:** Timezone field explicitly cleared to avoid fork side effects; behavior under timezone-related specs is intentionally reduced.
- **Study notes:** Dual-channel input (`spec\0time`) is important for corpus design.

### `sources/base-system/systemd/src/fuzz/fuzz-catalog.c`
- **Purpose:** Fuzzes catalog file import path using temporary file-backed input.
- **Important symbols/config:** `mkostemp_safe`, `write`, `catalog_import_file`.
- **Dependencies:** `catalog`, tempfile/fd/hashmap utilities.
- **Integration role:** Validates parser robustness for on-disk catalog format.
- **Risks:** Only checks crash-safety; ignores import result semantics.
- **Study notes:** File descriptor remains open; import reads from created temp path/name context.

### `sources/base-system/systemd/src/fuzz/fuzz-compress.c`
- **Purpose:** Fuzzes compression + `decompress_startswith` across algorithms with structured header.
- **Important symbols/config:** Custom `header` bitfield (`alg:2`, `sw_len`, `sw_alloc`, reserved words); compression buffer sizing and prefix checks.
- **Dependencies:** `compress.h`, test macros (`ASSERT_OK`), allocator/log.
- **Integration role:** Probes codec paths and partial-decompress prefix matching behavior.
- **Risks:** Disabled on OSS-Fuzz per build file; algorithm id from bitfield may map to unsupported values over time.
- **Study notes:** Header forward-compat fields are deliberate to keep corpus stable when harness evolves.

### `sources/base-system/systemd/src/fuzz/fuzz-env-file.c`
- **Purpose:** Fuzzes `.env` parsing through both line mode and key/value pair mode.
- **Important symbols/config:** Size cap 65536; `load_env_file` then rewind and `load_env_file_pairs`.
- **Dependencies:** `env-file.h`, `strv`, fd helpers.
- **Integration role:** Compares robustness of two related parsers over same bytes.
- **Risks:** No equivalence assertions between outputs; only parser stability.
- **Study notes:** Rewind (`fseek`) makes identical input path explicit.

### `sources/base-system/systemd/src/fuzz/fuzz-env-file.options`
- **Purpose:** LibFuzzer config for env-file harness.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** Harness tooling.
- **Integration role:** Mirrors in-code range guard.
- **Risks:** None notable.
- **Study notes:** Keep matching source cap to avoid wasted generated inputs.

### `sources/base-system/systemd/src/fuzz/fuzz-hostname-setup.c`
- **Purpose:** Fuzzes hostname file parsing routine.
- **Important symbols/config:** `read_etc_hostname_stream(..., substitute_wildcards=true, &ret)`.
- **Dependencies:** `hostname-setup.h`, file/log helpers.
- **Integration role:** Exercises `/etc/hostname` parsing normalization logic.
- **Risks:** No postcondition checks on returned hostname validity.
- **Study notes:** Stream-based input avoids filesystem dependency.

### `sources/base-system/systemd/src/fuzz/fuzz-json.c`
- **Purpose:** Broad API-surface fuzzer for `sd_json_variant` parsing, dump/transform/query/mutation APIs.
- **Important symbols/config:** `sd_json_parse_file`, dump flags (pretty/color/source), sort/normalize checks, metadata/source getters, set-field helpers, filter, merge, append.
- **Dependencies:** `sd-json`, memstream, env/fd/string utilities.
- **Integration role:** Acts as deep regression net for json variant object lifecycle and operations.
- **Risks:** Many operations run even on unusual variant types; assertions enforce internal consistency but may mask expected API error-space exploration.
- **Study notes:** `SYSTEMD_FUZZ_OUTPUT` gates output sink; otherwise dumps go to in-memory stream to reduce noise.

### `sources/base-system/systemd/src/fuzz/fuzz-main.c`
- **Purpose:** Standalone driver to run any compiled fuzzer outside OSS-Fuzz using file inputs.
- **Important symbols/config:** `NUMBER_OF_RUNS=4`; env override `SYSTEMD_FUZZ_RUNS`; loop over argv files calling `LLVMFuzzerTestOneInput`.
- **Dependencies:** file IO helpers, logging/test utilities, parse utilities.
- **Integration role:** Regression reproducer harness for local CI/dev workflows.
- **Risks:** Replays same buffer multiple times; stateful fuzz targets must tolerate repeated invocations.
- **Study notes:** Returns `EXIT_TEST_SKIP` passthrough if target requests skip semantics.

### `sources/base-system/systemd/src/fuzz/fuzz-time-util.c`
- **Purpose:** Fuzzes multiple time/timestamp parsers and timezone validation with same string input.
- **Important symbols/config:** `parse_timestamp`, `parse_sec*`, `parse_time`, `parse_nsec`, `timezone_is_valid`.
- **Dependencies:** `time-util`, allocator/log setup.
- **Integration role:** Shared parser hardening across time grammar entry points.
- **Risks:** No cross-parser consistency assertions; only crash/error-path exercise.
- **Study notes:** Single input string fans out to many parsing implementations, good for divergent behavior detection via sanitizers.

### `sources/base-system/systemd/src/fuzz/fuzz-udev-database.c`
- **Purpose:** Fuzzes internal udev database file reader using temp file.
- **Important symbols/config:** `fmkostemp_safe(...,"r+")`, optional fwrite if non-empty, `device_new_aux`, `device_read_db_internal_filename`.
- **Dependencies:** device internal/private APIs, tempfile/fd helpers.
- **Integration role:** Targets low-level device DB parsing logic not exposed via stable public API.
- **Risks:** Internal API fuzzing can be sensitive to format assumptions and side effects.
- **Study notes:** Writes exact bytes and flushes before parse, preserving corpus fidelity.

### `sources/base-system/systemd/src/fuzz/fuzz-user-record.c`
- **Purpose:** Fuzzes JSON-to-user-record loading with permissive/full flags and post-load helper behaviors.
- **Important symbols/config:** Size cap 65536; `sd_json_parse`; `user_record_load(...FULL|PERMISSIVE)`; clone and several predicate/helper calls.
- **Dependencies:** `user-record`, `sd-json`, allocator/log.
- **Integration role:** Hardens user identity/account metadata parsing and derived checks.
- **Risks:** Permissive mode may accept malformed-but-tolerated structures, reducing strict-path coverage.
- **Study notes:** Tracks parse line number for syntax logs; good for repro diagnostics.

### `sources/base-system/systemd/src/fuzz/fuzz-varlink-idl.c`
- **Purpose:** Fuzzes varlink IDL parser, formatter, and consistency checker.
- **Important symbols/config:** Size cap `64*1024`; `sd_varlink_idl_parse`, `sd_varlink_idl_format`, `varlink_idl_consistent`.
- **Dependencies:** `sd-varlink-idl`, varlink util/log/alloc.
- **Integration role:** Covers interface definition language handling pipeline.
- **Risks:** Successful parse path only lightly asserted (format success + consistency check side effects ignored).
- **Study notes:** Straight parse-fail-fast harness; corpus should include both near-valid and structured-invalid IDL.

### `sources/base-system/systemd/src/fuzz/fuzz-varlink.c`
- **Purpose:** Event-driven protocol fuzzer simulating both varlink server-request and client-reply flows over socketpairs.
- **Important symbols/config:** `io_callback` performs chunked writes (max 143 bytes) and reads (137 bytes); `method_something`/`reply_callback` dump JSON; idle callback exits event loop.
- **Dependencies:** `sd-varlink`, `sd-event`, fd/errno/iovec/hexdump helpers.
- **Integration role:** Exercises framing, partial I/O handling, event-loop integration, and parser robustness under fragmented transport.
- **Risks:** Global `null` FILE pointer; heavy assert-based control flow can abort on recoverable transport edge cases.
- **Study notes:** Deliberate small chunking is key to triggering split-message code paths.

### `sources/base-system/systemd/src/fuzz/fuzz.h`
- **Purpose:** Shared fuzz harness utilities and common declarations.
- **Important symbols/config:** `LLVMFuzzerTestOneInput` declaration; `data_to_file`; `outside_size_range` honoring `FUZZ_USE_SIZE_LIMIT`; `fuzz_setup_logging` (CRIT-only); `DO_NOT_OPTIMIZE`.
- **Dependencies:** logging/assert/file IO shared headers.
- **Integration role:** Standardizes behavior across fuzz targets (input adaptation, size policy, logging suppression).
- **Risks:** `data_to_file` uses `fmemopen_unlocked`/`/dev/null` semantics that may differ across platforms.
- **Study notes:** `outside_size_range` upper bound is conditional, so options files and env settings jointly shape effective limits.

### `sources/base-system/systemd/src/fuzz/meson.build`
- **Purpose:** Build registration for fuzz targets.
- **Important symbols/config:** `simple_fuzzers += files(...)` list; `fuzz-compress.c` included only when `not want_ossfuzz` with comment referencing issue `#11018`.
- **Dependencies:** Meson build system variables from parent build scripts.
- **Integration role:** Defines which fuzzers are compiled in standard and OSS-Fuzz-like configurations.
- **Risks:** Divergent target sets across environments can hide regressions in excluded fuzzers.
- **Study notes:** Build-gating comment is an important breadcrumb when comparing local vs OSS-Fuzz coverage.

