# Research: sources/base-system/zstd/tests/cli-tests/determinism/multithread.sh.stdout.exact

Source group: `group-009616-94da0abdc334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/determinism/basic.sh`
- **Purpose:** Verifies single-threaded zstd output determinism across compression levels (`1..19`), `--long=18` mode (levels 1 and 19), and fast mode (`--fast=1`).
- **Important symbols/config:** Uses `NON_DETERMINISTIC` gate to skip active verification; relies on `md5hash` helper from `platform.sh`; uses `--single-thread`, `-q`, `-c`.
- **Dependencies:** `zstd`, `seq`, `ls`, shell, `md5hash`, test fixtures in `files/`, and environment vars from `$COMMON/platform.sh` plus `$CLI_TESTS`.
- **Integration role:** Produces stdout lines intended to match `basic.sh.stdout.exact`; no stderr expected.
- **Risks:** `for file in $(ls files/)` is whitespace-unsafe; md5 is non-cryptographic (fine for regression fingerprinting but weak against collisions); skip mode can hide real nondeterminism on affected builders.
- **Study notes:** Golden output maps input corpus shape (`g*`, `P*`) to exact compressed-byte fingerprints and catches codec/parameter behavior drift.

### `sources/base-system/zstd/tests/cli-tests/determinism/basic.sh.stderr.exact`
- **Purpose:** Golden stderr file; intentionally empty.
- **Integration role:** Asserts `basic.sh` should be silent on stderr in passing runs.
- **Risk/study note:** Any warning/noise from tools or platform changes will fail this expectation.

### `sources/base-system/zstd/tests/cli-tests/determinism/basic.sh.stdout.exact`
- **Purpose:** Canonical expected stdout for `basic.sh`, including every `level/file` label and md5 digest.
- **Important content:** Covers levels `1..19`, `--long=18` at levels 1 and 19, and fast level `-1`.
- **Integration role:** Snapshot baseline used by CLI test harness; regenerated via `make update-cli-tests` on intentional behavior/version changes.
- **Risks:** Large static fixture is brittle to legitimate compression-output evolution; updates must be deliberate and reviewed.

### `sources/base-system/zstd/tests/cli-tests/determinism/multithread.sh`
- **Purpose:** Tests determinism in multi-thread mode and cross-thread-count reproducibility.
- **Important symbols/config:** Skip when `NON_DETERMINISTIC` is set or `hasMT` is absent; uses `-T2` for digest matrix; uses `$DIFF` to byte-compare outputs from `-T1/-T2/-T4` against a reference `.good`.
- **Dependencies:** `zstd` built with MT support, `md5hash`, `$DIFF`, fixtures under `files/`.
- **Integration role:** Extends determinism coverage from single-thread to threaded paths and scheduling-sensitive code.
- **Risks:** Thread scheduling/platform nuances may expose flaky behavior; same whitespace-unsafe `ls` loop pattern.
- **Study notes:** The explicit file diff phase is stronger than hash-only checks for proving thread-count invariance for chosen parameters.

### `sources/base-system/zstd/tests/cli-tests/determinism/multithread.sh.stderr.exact`
- **Purpose:** Empty stderr golden for multithread determinism test.
- **Integration role:** Enforces no unexpected diagnostics during MT determinism checks.

### `sources/base-system/zstd/tests/cli-tests/determinism/multithread.sh.stdout.exact`
- **Purpose:** Golden stdout for MT test: digest matrices at levels `1,3,7,19`, long-mode digests, then “Vary number of threads…” progress lines.
- **Integration role:** Confirms both deterministic digest outputs and successful completion of thread-variation comparisons.
- **Study note:** Captures expected observable behavior for both hash-producing and diff-only stages.

### `sources/base-system/zstd/tests/cli-tests/determinism/reuse.sh`
- **Purpose:** Verifies compression context reuse does not alter output bytes when compressing multiple files in different orders.
- **Important symbols/config:** Local `validate()` compares generated `.zst` files to `.zst.good`; iterates levels `1..19`; gated by `NON_DETERMINISTIC`.
- **Dependencies:** `datagen`, `zstd`, `$DIFF`, single-thread mode.
- **Integration role:** Targets a subtle determinism vector (state carryover between sequential compressions in one invocation).
- **Risks:** Limited corpus (4 files) may miss edge-state interactions; assumes deterministic `datagen`.
- **Study notes:** Order permutations are intentionally crafted to stress prior-history effects in compressor context reuse.

### `sources/base-system/zstd/tests/cli-tests/determinism/reuse.sh.stderr.exact`
- **Purpose:** Empty stderr golden for reuse test.
- **Integration role:** Any stderr emission is treated as regression/noise.

### `sources/base-system/zstd/tests/cli-tests/determinism/reuse.sh.stdout.exact`
- **Purpose:** Expected stdout is just level numbers `1..19`.
- **Integration role:** Minimal progress contract; real pass/fail signal comes from `$DIFF` checks and nonzero exits.
- **Risk/study note:** Sparse output improves readability but gives less forensic detail when failures occur.

### `sources/base-system/zstd/tests/cli-tests/determinism/setup`
- **Purpose:** Per-test setup step copying fixture corpus from parent `../files` into working directory.
- **Dependencies:** `cp -r`, relative path assumptions, `set -e`.
- **Integration role:** Ensures each test run has local mutable fixture copies.
- **Risks:** Relative-path coupling to harness working directory; recursive copy cost for larger corpora.

### `sources/base-system/zstd/tests/cli-tests/determinism/setup_once`
- **Purpose:** One-time corpus generator for determinism suite.
- **Important symbols/config:** Uses `datagen -g<size>` and pattern variants `-P{0,10,25,50,75,90,100}`; sources `platform.sh`.
- **Dependencies:** `datagen`, shell filesystem operations, `$COMMON/platform.sh`.
- **Integration role:** Defines the canonical input dataset that all determinism tests consume.
- **Risks:** Dataset coverage is handcrafted and finite; missing adversarial/real-world files may leave gaps.
- **Study notes:** The mix of sizes and pattern percentages is designed to probe both incompressible and highly structured inputs.

