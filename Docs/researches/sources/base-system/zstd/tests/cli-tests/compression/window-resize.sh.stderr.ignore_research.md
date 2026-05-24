# Research: sources/base-system/zstd/tests/cli-tests/compression/window-resize.sh.stderr.ignore

Source group: `group-009614-e634afefb7fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/adapt.sh`
- **Purpose:** Validates `--adapt` compression mode and confirms adaptation still occurs with `--no-progress`.
- **Key symbols/config:** `--adapt`, `-vvvv`, `-19`, `--zstd=wlog=10`, grep for `"faster speed , lighter compression"`.
- **Dependencies:** `zstd`, `datagen`, `grep`, preexisting `file`/generated `file100M`.
- **Integration role:** Regression guard for adaptive parameter tuning behavior and its log signaling.
- **Risks:** String-match is brittle to log text changes; timing/perf sensitivity on very slow systems.
- **Study notes:** Uses tight window log + high level to force adaptation quickly.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/basic.sh`
- **Purpose:** Broad smoke test of core compression flags, stdout modes, gzip symlink behavior, and `--rm`.
- **Key symbols/config:** `-f -z -k -C --check --no-check --`, `-o/-fo`, `-c/--stdout`, `$ZSTD_SYMLINK_DIR/gzip`, `--rm`.
- **Dependencies:** `zstd`, optional gzip symlink, `println`, `cp`, `test`.
- **Integration role:** Baseline CLI contract coverage for common usage patterns.
- **Risks:** Conditional gzip branch may be skipped in some environments; relies on fixture file lifecycle.
- **Study notes:** Explicitly verifies input preservation for gzip-mode stdout compression.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/compress-literals.sh`
- **Purpose:** Verifies toggles for literal compression behavior.
- **Key symbols/config:** `--no-compress-literals`, `--compress-literals`, levels `-1`, `-19`, `--fast=1`.
- **Dependencies:** `zstd`, fixture `file`.
- **Integration role:** Confirms parameter acceptance and decodability under both modes.
- **Risks:** Does not assert ratio/bitstream-property differences, only successful decode.
- **Study notes:** Coverage spans normal, high compression, and fast modes.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/format.sh`
- **Purpose:** Tests `--format` output across supported container formats.
- **Key symbols/config:** `--format=zstd|gzip|lz4|xz|lzma`, helper funcs `zstd_supports_format`, `format_extension`.
- **Dependencies:** Sourced `$COMMON/format.sh`, `zstd`.
- **Integration role:** Ensures multi-format build/runtime support is correctly wired.
- **Risks:** Format coverage is environment/build-dependent; unsupported formats silently skipped.
- **Study notes:** Validates both file output and streaming (`-c` piped to `-t --format=...`).

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/golden.sh`
- **Purpose:** Runs recursive compression/decompression against golden corpus; includes specific regression scenario.
- **Key symbols/config:** `$ZSTD_REPO_DIR/tests/golden-compression/`, `-rf`, `--output-dir-mirror`, `--target-compressed-block-size=1024`, `-19 --zstd=mml=7`.
- **Dependencies:** `cp`, `zstd`, repo golden assets.
- **Integration role:** High-value corpus regression and block-splitter corruption guard (PR #3517 mention).
- **Risks:** Assumes golden corpus path exists; recursive operations are heavier/slower.
- **Study notes:** Tests default and tuned block sizing plus historical bug trigger parameters.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/gzip-compat.sh`
- **Purpose:** Checks gzip-compatible frontend options when invoked via gzip symlink.
- **Key symbols/config:** `--fast`, `--best`, `-n/--no-name`, `-d`, `-c`.
- **Dependencies:** `$ZSTD_SYMLINK_DIR/gzip`, `grep`.
- **Integration role:** Compatibility assurance for users/scripts expecting gzip semantics.
- **Risks:** `grep -qv file file.gz` is heuristic (depends on raw bytes not containing string by chance).
- **Study notes:** Confirms no original filename embedding under `--no-name`.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/levels.sh`
- **Purpose:** Comprehensive test of compression-level semantics, ordering, clamping, overflow handling, and `ZSTD_CLEVEL`.
- **Key symbols/config:** `--fast=N`, `-1/-19/--max/-0`, clamp check via `-99`, overflow with `5000000000`, env var override/invalid cases.
- **Dependencies:** `datagen`, `zstd`, `cmp`, `grep`, helper funcs `cmp_size`, `die`.
- **Integration role:** Core behavioral contract for level parsing and precedence (`CLI` over env).
- **Risks:** Version/arch-dependent branch (`32-bit` detection); exact diagnostics can drift across releases.
- **Study notes:** Uses file-size ordering as proxy for level effectiveness and validates invalid env falls back to default.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/levels.sh.stderr.exact`
- **Purpose:** Exact stderr golden for `levels.sh` (including `set -v` echoed commands and warnings).
- **Key symbols/config:** Captures overflow errors and invalid `ZSTD_CLEVEL` diagnostics verbatim.
- **Dependencies:** Test harness exact-match comparator.
- **Integration role:** Locks user-visible diagnostics/output stability.
- **Risks:** Very brittle to wording/format changes, platform output differences, or minor logging adjustments.
- **Study notes:** Includes decompression summaries and “Ignore environment variable...” messages as expected behavior.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/long-distance-matcher.sh`
- **Purpose:** Validates long-distance matching option parsing and successful decode.
- **Key symbols/config:** `--long`, `--long=20`.
- **Dependencies:** `zstd`, fixture `file`.
- **Integration role:** Smoke coverage for LDM-enabled compression modes.
- **Risks:** No explicit assertion on window/match behavior beyond round-trip success.
- **Study notes:** Minimal contract test for flag acceptance.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/multi-threaded.sh`
- **Purpose:** Tests multi-thread-related flags for compression and decompression warning semantics.
- **Key symbols/config:** `--single-thread`, `-T2`, `-T0`, `--auto-threads=logical|physical`, `--jobsize=1M`, `ZSTD_NBTHREADS`, `-d/-df`.
- **Dependencies:** `zstd`, fixture files.
- **Integration role:** Ensures threading controls behave and decompression warning policy is correct.
- **Risks:** Warning behavior may be implementation-policy dependent; test assumes exact trigger conditions.
- **Study notes:** Explicitly verifies no warning when thread count effectively resolves to `1` or when set via env var.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/multi-threaded.sh.stderr.exact`
- **Purpose:** Exact stderr expectations for `multi-threaded.sh`, including warning lines.
- **Key symbols/config:** Repeated `file.zst : 65537 bytes` and `Warning : decompression does not support multi-threading`.
- **Dependencies:** Exact stderr matching in harness.
- **Integration role:** Freezes warning emission count/placement.
- **Risks:** Fragile to cosmetic output changes or size changes from fixture variation.
- **Study notes:** Useful to validate not just presence but selective emission of warning cases.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/multiple-files.sh`
- **Purpose:** Validates mixed multi-input handling with regular files and stdin (`-`) in both compress and decompress paths.
- **Key symbols/config:** `zstd ./file1 - ./file2`, `zstd -d ./file1.zst - file2.zst`, `-c`.
- **Dependencies:** `echo`, `cat`, `rm`, `zstd`.
- **Integration role:** Contract test for argument ordering/stream multiplexing behavior.
- **Risks:** Behavior can be non-obvious; output order expectations are strict.
- **Study notes:** Exercises stdin interleaving with file arguments in both directions.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/multiple-files.sh.stdout.exact`
- **Purpose:** Exact stdout golden for `multiple-files.sh`.
- **Key symbols/config:** Captures ordered outputs: `stdin`, `file1`, `file2`, and `-c` ordering.
- **Dependencies:** Harness stdout exact matcher.
- **Integration role:** Guards stable output sequencing for multi-file + stdin workflows.
- **Risks:** Sensitive to formatting/newline changes.
- **Study notes:** Documents expected ordering semantics clearly.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/row-match-finder.sh`
- **Purpose:** Tests enabling/disabling row match finder.
- **Key symbols/config:** `--row-match-finder`, `--no-row-match-finder`, level `-7`.
- **Dependencies:** `zstd`, fixture `file`.
- **Integration role:** Basic flag coverage for an algorithmic switch.
- **Risks:** No deep behavioral assertion (only successful run).
- **Study notes:** Level `-7` likely chosen because RMF is relevant in that range.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/setup`
- **Purpose:** Common fixture setup for compression tests.
- **Key symbols/config:** `datagen > file`, `file0`, `file1`.
- **Dependencies:** `datagen`.
- **Integration role:** Provides deterministic-ish test inputs across scripts.
- **Risks:** If `datagen` behavior changes, many tests’ expected outputs/sizes may shift.
- **Study notes:** Multiple files support multi-input tests.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/stream-size.sh`
- **Purpose:** Verifies stream size metadata options for piped input.
- **Key symbols/config:** `--stream-size=7654`, `--size-hint=7000`.
- **Dependencies:** `datagen`, `zstd`.
- **Integration role:** Confirms size signaling/hint options don’t break decode pipeline.
- **Risks:** Only checks decode success, not metadata quality/perf impacts.
- **Study notes:** Good minimal check for streaming-only use cases.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/verbose-wlog.sh`
- **Purpose:** Ensures verbose output and listing report expected window log/window size for normal vs `--long`.
- **Key symbols/config:** `-vv -19`, `--long`, `-l`, redirects via stdin `< file`.
- **Dependencies:** `zstd`, sourced `$COMMON/platform.sh`.
- **Integration role:** Validates observability output for compression parameters.
- **Risks:** Relies on textual diagnostics; platform-specific differences possible.
- **Study notes:** Paired with glob match files to tolerate surrounding output noise.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/verbose-wlog.sh.stderr.glob`
- **Purpose:** Pattern-based stderr expectations for `verbose-wlog.sh`.
- **Key symbols/config:** `*wlog=23*`, `*wlog=27*`.
- **Dependencies:** Harness glob matcher.
- **Integration role:** Confirms both standard and long-mode window-log values are reported.
- **Risks:** Still sensitive if key token names change.
- **Study notes:** Glob matching is less brittle than exact transcript matching.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/verbose-wlog.sh.stdout.glob`
- **Purpose:** Pattern-based stdout expectations for listed window sizes.
- **Key symbols/config:** `*Window Size: 8388608 B*`, `*Window Size: 134217728 B*`.
- **Dependencies:** Harness glob matcher.
- **Integration role:** Verifies reported effective window sizes align with prior wlog outputs.
- **Risks:** Formatting/unit style changes could break patterns.
- **Study notes:** Connects algorithm parameter (`wlog`) to user-facing size report.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/window-resize.sh`
- **Purpose:** Tests large-window behavior and listing output after compression with long window + no content size.
- **Key symbols/config:** `datagen -g1G`, `--long=30 -1 --single-thread --no-content-size`, `zstd -l -v`.
- **Dependencies:** `datagen`, `zstd`, large temporary storage.
- **Integration role:** Regression coverage for window resizing/reporting on large inputs.
- **Risks:** Resource-heavy (1 GiB generation), potential slowness in constrained CI.
- **Study notes:** Explicit cleanup removes large artifacts; comment indicates stderr banner should be ignored.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/window-resize.sh.stderr.ignore`
- **Purpose:** Declares stderr should be ignored for `window-resize.sh`.
- **Key symbols/config:** Empty ignore file.
- **Dependencies:** Harness rule for `.stderr.ignore`.
- **Integration role:** Avoids failures from non-semantic banner/version text.
- **Risks:** Could mask unexpected stderr regressions for this test.
- **Study notes:** Intent is to focus validation on stdout-reported window size.

## FILE: `sources/base-system/zstd/tests/cli-tests/compression/window-resize.sh.stdout.glob`
- **Purpose:** Pattern match for expected large window size report.
- **Key symbols/config:** `Window Size: 1.000 GiB (1073741824 B)`.
- **Dependencies:** Harness glob matcher.
- **Integration role:** Asserts window-resize result is visible and numerically correct in listing output.
- **Risks:** Formatting precision or unit-label changes can break glob.
- **Study notes:** Serves as the primary assertion for `window-resize.sh`.

