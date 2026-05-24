# Research: sources/virtualization-containers/crun/tests/fuzzing/run-tests.sh

Source group: `group-029476-5b0814ee5909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/tests/fuzzing/Dockerfile`

### Purpose
Defines a Fedora-based fuzzing environment for `crun` that builds/install tooling, fetches fuzz corpora, and sets an entrypoint to run fuzz tests.

### Important symbols / configuration
- `FROM quay.io/fedora/fedora:latest`
  - Uses rolling `latest` base image.
- `dnf install ...`
  - Installs build toolchain + fuzzing/runtime deps (e.g., `clang`, `golang`, `autotools`, `json-c-devel`, `libseccomp-devel`, `systemd-devel`, `libunwind-devel`, `libzstd-devel`).
- `git clone https://github.com/giuseppe/containers-fuzzing-corpus /testcases`
  - Pulls seed corpora used by the fuzz runs.
- `git clone --depth 1 https://github.com/google/honggfuzz.git ...`
  - Builds honggfuzz from source and installs to `/usr`.
  - Patches honggfuzz `Makefile` to append `-lzstd` to `LDFLAGS`.
- `COPY run-tests.sh /usr/local/bin`
- `WORKDIR /crun`
- `ENTRYPOINT /usr/local/bin/run-tests.sh`

### Dependencies
- External network dependencies at build time:
  - Fedora repos (DNF packages)
  - GitHub repos (`containers-fuzzing-corpus`, `honggfuzz`)
- Assumes `run-tests.sh` exists in build context.
- Assumes runtime source tree mounted/present at `/crun`.

### Integration role
Acts as the reproducible test container for fuzz CI/local fuzz runs: bootstraps toolchain + corpora + honggfuzz, then defers execution logic to `run-tests.sh`.

### Risks
- Non-reproducibility:
  - `fedora:latest` and unpinned package versions.
  - Unpinned corpus repo commit.
- Supply-chain / availability risk from live GitHub clones.
- Local source patching of honggfuzz `Makefile` may break if upstream file format changes.

### Study notes
- The `-lzstd` patch implies a known link requirement for this environment.
- `--depth 1` for honggfuzz favors speed over auditability/reproducibility.

---

## `sources/virtualization-containers/crun/tests/fuzzing/run-tests.sh`

### Purpose
Builds `crun` with fuzzing/sanitizer instrumentation, then runs honggfuzz across multiple `FUZZING_MODE` inputs and corpus directories, failing on detected crashes.

### Important symbols / configuration
- Shell behavior:
  - `set -xeu` (trace, fail-fast, undefined var errors).
- Runtime knobs:
  - `TIMEOUT` default `10`
  - `RUN_TIME` default `600`
  - `VERBOSITY` optional passthrough
  - `CORPUS` default `/testcases`
- Test accounting:
  - `N_TESTS=9`
  - `SINGLE_RUN_TIME=$(( RUN_TIME / N_TESTS ))`
- Build flags:
  - `./configure --enable-embedded-blake3 ... CC=hfuzz-clang`
  - `HFUZZ_CC_UBSAN=1 HFUZZ_CC_ASAN=1`
  - `CPPFLAGS="-D FUZZER"`
  - `CFLAGS` includes `-fsanitize-coverage=trace-pc-guard,trace-cmp,trace-div,indirect-calls`
- Execution function:
  - `run_test <FUZZING_MODE> <TEST_CASE>`
  - Calls `honggfuzz --exit_upon_crash ... -- tests/tests_libcrun_fuzzer`
  - Extracts trailing output and asserts `crashes_count:0`.

### Dependencies
- Requires tools/binaries from Docker image:
  - `honggfuzz`, `hfuzz-clang`, autotools toolchain.
- Requires project scripts/targets:
  - `./autogen.sh`, `./configure`, `tests/tests_libcrun_fuzzer`.
- Requires corpus directories under `/testcases` (except one `random-data` case).

### Integration role
This is the orchestrator script for fuzz regression/smoke in CI-like container runs: clean tree, instrumented build, execute mode-specific fuzz sessions, and return non-zero on crash evidence.

### Risks
- **Timing mismatch:** `N_TESTS=9` but script invokes `run_test` 10 times (`FUZZING_MODE` 0..9). Per-test runtime budget is inflated relative to actual test count logic.
- Output parsing fragility:
  - `tail -n 2` + grep for `crashes_count:0` depends on honggfuzz output format.
- `git clean -fdx` is destructive to untracked files in `/crun`.
- `FUZZING_MODE` behavior is implicit (consumed by fuzzer binary); mapping is not documented here.
- `random-data` directory is empty unless honggfuzz mutates/generated inputs suffice; effectiveness may vary.

### Study notes
- Good defensive pattern: `--exit_upon_crash` + explicit crash count check.
- Sanitizer + coverage instrumentation indicates this is both bug-finding and regression-guard fuzzing, not just corpus replay.

