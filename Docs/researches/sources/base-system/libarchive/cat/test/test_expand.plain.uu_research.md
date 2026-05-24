# Research: sources/base-system/libarchive/cat/test/test_expand.plain.uu

Source group: `group-003606-f1539a67bac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/cat/test/CMakeLists.txt`
- **Purpose:** Defines build/test wiring for `bsdcat_test` when both `ENABLE_CAT` and `ENABLE_TEST` are on.
- **Key config/symbols:** `bsdcat_test_SOURCES`; conditional ACL link logic (`ENABLE_ACL`, `HAVE_LIBACL`, `HAVE_LIBRICHACL`); `COMPILE_DEFINITIONS LIST_H`; `GENERATE_LIST_H(...)`; `DISCOVER_TESTS(...)`; custom target `run_bsdcat_test`.
- **Dependencies:** test harness sources in `../../test_utils`, generated `list.h`, optional ACL/richacl libs, built `bsdcat` binary.
- **Integration role:** Registers the executable, auto-discovers test cases from sources, and hooks test run into `run_all_tests`.
- **Risks/study notes:** Generated `list.h` depends on `DEFINE_TEST` pattern integrity; ACL feature matrix can cause platform-specific link behavior.

## FILE: `sources/base-system/libarchive/cat/test/test.h`
- **Purpose:** Common test configuration header for `bsdcat` CLI tests.
- **Key config/symbols:** `KNOWNREF`, `ENVBASE` (`BSDCAT`), `PROGRAM` (`bsdcat`), `PROGRAM_ALIAS` (`cat`), `EXTRA_VERSION` using `systemf("%s --version", testprog)`.
- **Dependencies:** `test_common.h` (shared harness APIs/macros).
- **Integration role:** Standardizes program identity and harness behavior across all `DEFINE_TEST(...)` units.
- **Risks/study notes:** Changing macro values affects all tests; `EXTRA_VERSION` currently only exercises execution, not output content.

## FILE: `sources/base-system/libarchive/cat/test/test_0.c`
- **Purpose:** Environment sanity test before deeper cases run.
- **Key config/symbols:** `DEV_NULL` platform split; checks `stat(testprogfile)`, executable bits, and successful `--version`.
- **Dependencies:** harness globals (`testprog`, `testprogfile`) and assert helpers.
- **Integration role:** Fast-fails if test binary is missing/non-executable.
- **Risks/study notes:** Uses mode bit check `(st_mode & 0111)` which is POSIX-centric; TODO notes missing reference-file availability verification.

## FILE: `sources/base-system/libarchive/cat/test/test_empty.gz.uu`
- **Purpose:** Uuencoded fixture for an empty gzip file.
- **Key config/symbols:** `begin ... test_empty.gz` payload.
- **Dependencies:** Decoded via `extract_reference_file(...)`.
- **Integration role:** Input for `test_empty_gz`.
- **Risks/study notes:** Fixture integrity is critical; corruption can look like decompressor regression.

## FILE: `sources/base-system/libarchive/cat/test/test_empty.lz4.uu`
- **Purpose:** Uuencoded empty LZ4 fixture.
- **Key config/symbols:** `test_empty.lz4` payload.
- **Dependencies:** Harness extraction step.
- **Integration role:** Input for `test_empty_lz4`.
- **Risks/study notes:** Platform builds without LZ4 support are expected to skip/fail-gated in test logic.

## FILE: `sources/base-system/libarchive/cat/test/test_empty.xz.uu`
- **Purpose:** Uuencoded empty XZ fixture.
- **Key config/symbols:** `test_empty.xz` payload.
- **Dependencies:** `extract_reference_file`.
- **Integration role:** Input for `test_empty_xz`.
- **Risks/study notes:** Good sentinel for “no output/no error” behavior on valid empty compressed input.

## FILE: `sources/base-system/libarchive/cat/test/test_empty.zst.uu`
- **Purpose:** Uuencoded empty Zstandard fixture.
- **Key config/symbols:** `test_empty.zst` payload.
- **Dependencies:** Harness fixture extraction.
- **Integration role:** Input for `test_empty_zstd`.
- **Risks/study notes:** Exercises optional zstd support path and skip behavior.

## FILE: `sources/base-system/libarchive/cat/test/test_empty_gz.c`
- **Purpose:** Verifies empty gzip expands to empty stdout with no stderr.
- **Key config/symbols:** `DEFINE_TEST(test_empty_gz)`, `canGzip()` fallback/skip gate.
- **Dependencies:** `extract_reference_file`, `systemf`, `assertEmptyFile`, codec capability probe.
- **Integration role:** Confirms gzip decoding and CLI output discipline.
- **Risks/study notes:** Dual condition (`f == 0 || canGzip()`) avoids false failures on unsupported platforms.

## FILE: `sources/base-system/libarchive/cat/test/test_empty_lz4.c`
- **Purpose:** Same pattern as gzip test for empty LZ4 input.
- **Key config/symbols:** `canLz4()` gating.
- **Dependencies:** Shared harness + LZ4 capability probe.
- **Integration role:** Validates LZ4 decode integration in `bsdcat`.
- **Risks/study notes:** Unsupported builds should skip, not hard-fail.

## FILE: `sources/base-system/libarchive/cat/test/test_empty_xz.c`
- **Purpose:** Empty XZ decode behavior test.
- **Key config/symbols:** `canXz()` gating.
- **Dependencies:** Harness command execution and assertions.
- **Integration role:** Covers XZ decompressor path.
- **Risks/study notes:** Ensures silent success on empty stream.

## FILE: `sources/base-system/libarchive/cat/test/test_empty_zstd.c`
- **Purpose:** Empty Zstd decode behavior test.
- **Key config/symbols:** `canZstd()` gating.
- **Dependencies:** Shared test harness and codec probe.
- **Integration role:** Covers zstd reader path.
- **Risks/study notes:** Similar skip-vs-fail semantics as other optional codec tests.

## FILE: `sources/base-system/libarchive/cat/test/test_error.c`
- **Purpose:** Validates error handling for missing input file.
- **Key config/symbols:** expects nonzero exit; `assertEmptyFile("test.out")`; `assertNonEmptyFile("test.err")`.
- **Dependencies:** harness file assertions and process runner.
- **Integration role:** Basic negative-path CLI behavior contract.
- **Risks/study notes:** Does not assert specific error text, only stderr non-empty.

## FILE: `sources/base-system/libarchive/cat/test/test_error_mixed.c`
- **Purpose:** Checks mixed inputs where one file is missing still emit valid outputs for existing files plus error status.
- **Key config/symbols:** three inputs (`plain`, missing, `Z`), expected concatenated stdout text, non-empty stderr.
- **Dependencies:** reference extraction for valid files; harness assertions.
- **Integration role:** Verifies partial-processing semantics and ordering under error.
- **Risks/study notes:** Assumes output order matches argument order despite intermediate failure.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.Z.uu`
- **Purpose:** Uuencoded `.Z` compressed fixture.
- **Key config/symbols:** `test_expand.Z` payload.
- **Dependencies:** decoded at runtime by harness.
- **Integration role:** Input for `test_expand_Z` and mixed tests.
- **Risks/study notes:** Legacy compress format coverage is important for compatibility.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.bz2.uu`
- **Purpose:** Uuencoded bzip2 fixture with known text payload.
- **Key config/symbols:** `test_expand.bz2` payload.
- **Dependencies:** extraction + bzip2 decoder path.
- **Integration role:** Input for `test_expand_bz2`.
- **Risks/study notes:** Used to verify exact stdout content string.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.gz.uu`
- **Purpose:** Uuencoded gzip fixture.
- **Key config/symbols:** `test_expand.gz` payload.
- **Dependencies:** extraction and gzip decode support.
- **Integration role:** Input for `test_expand_gz`.
- **Risks/study notes:** Paired with strict expected text assertion.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.lz4.uu`
- **Purpose:** Uuencoded LZ4 fixture.
- **Key config/symbols:** `test_expand.lz4` payload.
- **Dependencies:** extraction and LZ4 support.
- **Integration role:** Input for `test_expand_lz4`.
- **Risks/study notes:** Supports codec-specific regression detection.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.plain.uu`
- **Purpose:** Uuencoded plain-text fixture (no compression).
- **Key config/symbols:** `test_expand.plain` payload.
- **Dependencies:** extraction only (no decompressor required).
- **Integration role:** Baseline pass-through case and mixed-order tests.
- **Risks/study notes:** Confirms `bsdcat` handles normal files as cat-like passthrough.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.xz.uu`
- **Purpose:** Uuencoded XZ fixture.
- **Key config/symbols:** `test_expand.xz` payload.
- **Dependencies:** extraction and XZ decode path.
- **Integration role:** Input for `test_expand_xz`.
- **Risks/study notes:** Exact-output comparison guards against decoding/content truncation regressions.

## FILE: `sources/base-system/libarchive/cat/test/test_expand.zst.uu`
- **Purpose:** Uuencoded Zstd fixture.
- **Key config/symbols:** `test_expand.zst` payload.
- **Dependencies:** extraction and zstd decoder support.
- **Integration role:** Input for `test_expand_zstd`.
- **Risks/study notes:** Covers modern codec support path.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_Z.c`
- **Purpose:** Asserts `.Z` file expands to known content with no stderr.
- **Key config/symbols:** fixed expected stdout `"contents of test_expand.Z.\n"`.
- **Dependencies:** fixture extraction + command invocation.
- **Integration role:** Legacy compression functional test.
- **Risks/study notes:** No capability gate here; implies `.Z` support is expected in baseline build.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_bz2.c`
- **Purpose:** Validates bzip2 expansion output and silent stderr.
- **Key config/symbols:** `canBzip2()` support gate.
- **Dependencies:** fixture extraction, capability probe, output assertions.
- **Integration role:** Optional codec coverage.
- **Risks/study notes:** Gate avoids false negatives when feature not compiled in.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_gz.c`
- **Purpose:** Validates gzip expansion output.
- **Key config/symbols:** `canGzip()` gate + exact text assertion.
- **Dependencies:** shared harness and gzip path.
- **Integration role:** Core compressed format smoke/behavior test.
- **Risks/study notes:** Same skip logic pattern as other optional codecs.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_lz4.c`
- **Purpose:** Validates LZ4 expansion output.
- **Key config/symbols:** `canLz4()` gate.
- **Dependencies:** harness + LZ4 decode path.
- **Integration role:** Optional codec regression coverage.
- **Risks/study notes:** Helps detect argument handling + decompression output correctness together.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_mixed.c`
- **Purpose:** Tests ordered concatenation for mixed compressed (`.Z`) and plain files.
- **Key config/symbols:** two-file invocation; multi-line expected stdout.
- **Dependencies:** both fixtures extracted before run.
- **Integration role:** Integration behavior for multi-argument processing across formats.
- **Risks/study notes:** Good check that stream switching across formats is stable.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_plain.c`
- **Purpose:** Baseline plain-file cat behavior check.
- **Key config/symbols:** expected exact content, empty stderr.
- **Dependencies:** fixture extraction and generic CLI execution.
- **Integration role:** Control test to isolate decompressor issues from generic I/O issues.
- **Risks/study notes:** If this fails, failures in codec tests may be secondary symptoms.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_xz.c`
- **Purpose:** Validates XZ expansion output.
- **Key config/symbols:** `canXz()` gate and exact expected stdout string.
- **Dependencies:** extraction + XZ capability path.
- **Integration role:** Optional XZ decompression coverage.
- **Risks/study notes:** Skip-on-unsupported behavior is part of test contract.

## FILE: `sources/base-system/libarchive/cat/test/test_expand_zstd.c`
- **Purpose:** Validates Zstd expansion output.
- **Key config/symbols:** `canZstd()` support gate.
- **Dependencies:** fixture extraction, process run, assertions.
- **Integration role:** Modern codec behavior coverage.
- **Risks/study notes:** Ensures no stderr noise on successful decode.

## FILE: `sources/base-system/libarchive/cat/test/test_help.c`
- **Purpose:** Verifies help-path UX for `--help` and `-h`.
- **Key config/symbols:** `in_first_line(...)` helper; checks return code, empty stderr, first line contains `bsdcat`, and exact stdout equality between flags.
- **Dependencies:** `slurpfile`, file equality/assert helpers, command runner.
- **Integration role:** CLI interface contract test (not codec-specific).
- **Risks/study notes:** Does not validate full help schema; TODO indicates intentionally shallow content check.

## FILE: `sources/base-system/libarchive/cat/test/test_stdin.c`
- **Purpose:** Ensures reading from stdin (redirected from null device) succeeds with empty output.
- **Key config/symbols:** platform-specific `DEV_NULL`; `<DEV_NULL` redirection.
- **Dependencies:** shell redirection semantics; harness assertions.
- **Integration role:** Confirms no-argument/stdin code path is stable.
- **Risks/study notes:** Relies on shell behavior and platform null-device naming.

## FILE: `sources/base-system/libarchive/cat/test/test_version.c`
- **Purpose:** Version output contract test.
- **Key config/symbols:** `assertVersion(testprog, "bsdcat")`.
- **Dependencies:** harness-provided `assertVersion`.
- **Integration role:** Keeps CLI identity/version behavior consistent.
- **Risks/study notes:** Delegates matching strictness to harness; direct expected format not visible here.

