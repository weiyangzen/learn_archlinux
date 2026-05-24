# Research: sources/base-system/zstd/tests/DEPRECATED-test-zstd-speed.py

Source group: `group-009605-039f2dc57ea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/.gitignore`
- **Purpose**: Keeps test/build outputs and local runtime artifacts out of version control.
- **Important entries**: ignores many generated test binaries (`fullbench`, `fuzzer`, `zstreamtest*`, etc.), temp dirs/files (`tmp*`, `zstdtest`, `speedTest`), compressed artifacts (`*.zst`, `*.gz`, `*.zstd`), and local scripts/PIDs.
- **Integration role**: Supports repeatable local/CI test runs without dirtying git state.
- **Risks**: Broad globs (`tmp*`, `hello*`, `world`) can hide accidentally-important local files; explicit negations (`!gzip/hufts-segv.gz`, `!golden-decompression/*.zst`) are critical fixtures.

---

### `sources/base-system/zstd/tests/DEPRECATED-test-zstd-speed.py`
- **Purpose**: Legacy continuous benchmark watcher for zstd branches/commits; sends regression emails. Marked deprecated in favor of `automated_benchmarking.py`.
- **Important symbols/config**:
  - Thresholds: `--lowerLimit`, `--ratioLimit`, `--maxLoadAvg`, `--lastCLevel`.
  - Loop behavior: polls repo every `--sleepTime`, compares against prior result logs.
  - Build matrix: gcc `zstd`, gcc `zstd32`, clang `zstd_clang`.
- **Dependencies**: `git`, `make`, `clang`, `gcc`, `taskset` (Linux), `mutt`/`mail`, Python stdlib.
- **Integration role**: Historical performance regression monitor, writing per-branch result files in `tests/speedTest`.
- **Risks**:
  - Uses shell commands with string concatenation.
  - Assumes filenames without spaces (explicit limitation).
  - Executes `git checkout -- .` in loop (destructive to local changes in clone).
  - Load-average gating is host-specific/noisy.
- **Study notes**: Useful to understand prior benchmark policy and alert thresholds, but not a good base for new tooling.

---

### `sources/base-system/zstd/tests/Makefile`
- **Purpose**: Central build/test orchestration for zstd test binaries and test suites.
- **Important symbols/config**:
  - `ZSTD_LEGACY_SUPPORT`, `DEBUGLEVEL`, `MULTITHREAD_CPP/LD`, `ZSTREAM_TESTTIME`, `FUZZERTEST`.
  - Target families: build tools (`fullbench`, `fuzzer`, `zstreamtest`, `decodecorpus`, etc.), validation targets (`test-*`, `check`, `test-all`, `test-valgrind`), helper scripts (`versionsTest`, `automated_benchmarking`).
  - Auto-derived object lists from `libzstd.mk` source lists.
- **Dependencies**: GNU make, C toolchain, zstd lib/programs subdirs, Python for script targets, platform tools (`valgrind`, `diff`, optional `qemu`).
- **Integration role**: Primary entrypoint for building/testing under `tests`; bridges internal library sources and CLI program binaries.
- **Risks**:
  - Includes direct internal source/object wiring; fragile if internal file layout changes.
  - Some DLL targets marked broken.
  - Mixed platform branches can diverge behavior.
- **Study notes**: Start with `make list`, `make test`, `make test-all` to map coverage surface.

---

### `sources/base-system/zstd/tests/README.md`
- **Purpose**: Human-oriented map of test tools/scripts and usage.
- **Important content**:
  - Describes `datagen`, `fullbench`, `fuzzer`, `paramgrill`, `zstreamtest`, `decodecorpus`.
  - Documents `automated_benchmarking.py` modes and arguments.
  - Flags `test-zstd-speed.py` as deprecated.
- **Dependencies**: Documentation only.
- **Integration role**: Onboarding reference for developers running test/benchmark tooling.
- **Risks**: Can drift from actual CLI behavior or Makefile targets.
- **Study notes**: Treat as orientation, then verify with script `--help` and Makefile.

---

### `sources/base-system/zstd/tests/automated_benchmarking.py`
- **Purpose**: Active benchmark automation comparing PR builds against `facebook:dev` baseline, with optional continuous polling/email.
- **Important symbols/config**:
  - `GITHUB_API_PR_URL`, `RELEASE_BUILD`, regression tolerances (`CSPEED_REGRESSION_TOLERANCE`, `DSPEED_REGRESSION_TOLERANCE`).
  - Modes: `fastmode`, `onetime`, `current`, `continuous`.
  - Supports directory benchmarks and dictionary-based benchmarks.
- **Dependencies**: Python stdlib (`urllib`, `subprocess`, `pickle`), git, make, network access to GitHub API, optional `mutt`.
- **Integration role**: Replaces deprecated speed script for PR regression monitoring.
- **Risks**:
  - Uses `os.system` with shell command strings.
  - No GitHub API auth/rate-limit handling.
  - `get_regressions_dictionary()` has a likely indentation bug: returns inside first loop iteration.
  - `glob("{}/**")` without recursive flag may under-collect files depending on Python behavior.
- **Study notes**: Validate benchmark parsing robustness (`parse_benchmark_output`) and harden process isolation/cleanup before production use.

---

### `sources/base-system/zstd/tests/checkTag.c`
- **Purpose**: CI utility to validate that release tag prefix matches `ZSTD_VERSION_STRING`.
- **Important symbols/config**:
  - `validate(tag)`: expects `v<version...>` and prefix match with library version.
  - Exit codes: `0` compatible, `1` mismatch, `2` usage error.
- **Dependencies**: `zstd.h` for `ZSTD_VERSION_STRING`.
- **Integration role**: Release/test guard ensuring tag/version consistency.
- **Risks**: Prefix-only validation permits extra suffixes intentionally; strictness may be insufficient for some release policies.
- **Study notes**: Minimal, deterministic, good CI gate component.

---

### `sources/base-system/zstd/tests/check_size.py`
- **Purpose**: Simple file-size guard script (fail if file exceeds byte limit).
- **Important symbols/config**: positional args `FILE SIZE_LIMIT`.
- **Dependencies**: Python stdlib (`os`, `sys`); `subprocess` imported but unused.
- **Integration role**: Likely used in CI scripts to enforce artifact size budgets.
- **Risks**: No human-readable unit parsing; strict integer bytes only.
- **Study notes**: Good candidate for tiny cleanup (remove unused import, optional unit support).

---

### `sources/base-system/zstd/tests/datagencli.c`
- **Purpose**: CLI wrapper to generate synthetic compressible data to stdout for tests/benchmarks.
- **Important symbols/config**:
  - Defaults: `SIZE_DEFAULT`, `SEED_DEFAULT`, `COMPRESSIBILITY_DEFAULT`.
  - Options: `-g` size, `-s` seed, `-P` compressibility, hidden `-L` literal distribution, `-v`, `-h`.
  - Data paths: `RDG_genStdout()` for controlled compressibility; `LOREM_genOut()` fallback.
- **Dependencies**: `datagen.h`, `loremOut.h`, `util.h`.
- **Integration role**: Feeds reproducible input data into many test targets (`Makefile` pipelines).
- **Risks**: Custom argument parser with aggregated flags; invalid combinations may be harder to diagnose than `getopt`-style parsing.
- **Study notes**: Understand `-P` vs default lorem generation when reproducing benchmark conditions.

---

### `sources/base-system/zstd/tests/decodecorpus.c`
- **Purpose**: Advanced corpus/frame/block generator and self-test harness for decoder validation, including dictionary and streaming paths.
- **Important symbols/config**:
  - Generation modes: `gt_frame`, `gt_block`.
  - Major structs: `frame_t`, `cblockStats_t`, `dictInfo`, `frameHeader_t`.
  - Key options: `--content-size`, `--use-dict=`, `--gen-blocks`, `--max-block-size-log=`, `--max-content-size-log=`, `--block-type=`, `--literal-type=`, `--frame-header-only`, `--no-magic`.
  - Test routines: `runFrameTest`, `runBlockTest`, `testDecodeSimple/Streaming/WithDict`.
- **Dependencies**:
  - Public API: `zstd.h`, `zdict.h`, `xxhash.h`.
  - Internal/private APIs and internals: `zstd_internal.h`, `compress/zstd_compress.c`, `decompress/zstd_decompress_block.h`, FSE/HUF internals.
- **Integration role**: High-value fuzz-like generator used for decoder robustness and corpus creation.
- **Risks**:
  - Tight coupling to zstd internals (includes `.c` directly), so internal refactors can break it.
  - Large static/global buffers and complex state machine increase maintenance complexity.
  - Manual random synthesis can create subtle edge-condition dependencies.
- **Study notes**: Best file for understanding zstd frame/block format edge cases and entropy coding behaviors under randomized construction.

---

### `sources/base-system/zstd/tests/external_matchfinder.c`
- **Purpose**: Test sequence producer for external matchfinder API paths in stream tests.
- **Important symbols/config**:
  - `zstreamSequenceProducer()` dispatches by `EMF_testCase`.
  - `simpleSequenceProducer()` emits basic hash-based matches (`HLOG=10`, `MLS=4`).
  - Negative test cases intentionally produce invalid offsets/lengths or error returns.
- **Dependencies**: `external_matchfinder.h`, `zstd_compress_internal.h`.
- **Integration role**: Validates zstd behavior when user-supplied sequence producers are correct/incorrect.
- **Risks**:
  - Writes `outSeqs` based on test-case assumptions; relies on caller-provided capacity discipline.
  - Intended invalid cases can trip assertions/failures by design; must be isolated to tests.
- **Study notes**: Useful model for custom sequence producer contract and failure semantics.

---

### `sources/base-system/zstd/tests/external_matchfinder.h`
- **Purpose**: Header for external matchfinder test producer interface.
- **Important symbols/config**:
  - `EMF_testCase` enum defines scenario IDs.
  - Declares `zstreamSequenceProducer(...)`.
  - Uses `ZSTD_STATIC_LINKING_ONLY` to access `ZSTD_Sequence`.
- **Dependencies**: `zstd.h`.
- **Integration role**: Shared API contract between test producer implementation and test callers.
- **Risks**: Static-linking-only API dependence; may change across zstd API versions.
- **Study notes**: Enum semantics are documented in `.c`; keep both in sync.

---

### `sources/base-system/zstd/tests/fullbench.c`
- **Purpose**: Microbenchmark harness for many zstd API/internal scenarios (compression, decompression, streaming, sequence APIs, literal/sequence header decode paths).
- **Important symbols/config**:
  - Scenario table `kScenarios[]` maps name -> prep fn -> bench fn -> optional verifier.
  - Core runner: `benchMem()` with timed state (`BMK_*`) and MB/s reporting.
  - CLI knobs: `-b` scenario, `-l` level, `--zstd=` fine params, `-P` compressibility, `-B` sample size, `-i` iterations.
  - Uses global contexts (`g_zcc`, `g_zdc`, `g_cstream`, `g_dstream`) per scenario run.
- **Dependencies**:
  - Public + static-linking API (`zstd.h`).
  - Internal headers and, for non-DLL path, decoder internals (`zstd_internal.h`, decompress internals).
  - Helper modules: `benchfn`, `datagen`, `lorem`, `util`.
- **Integration role**: Performance/regression microscope for both public APIs and internal hot paths.
- **Risks**:
  - Includes internal/private interfaces; susceptible to internal API churn.
  - Complex prep/verify paths can invalidate measurements if assumptions break.
  - Scenario behavior differs with `ZSTD_DLL_IMPORT`.
- **Study notes**: Start by benchmarking single scenario (`-b#`) and inspect prep function for what exactly is being timed.

