# Research: sources/virtualization-containers/crun/contrib/honggfuzz.sh

Source group: `group-029444-338c03d8193d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/contrib/honggfuzz.sh`

### Purpose
Build-and-run helper script for fuzzing `crun` with `honggfuzz`. It prepares a minimal local state, compiles with fuzzing instrumentation, and launches the fuzzer against a specific fuzz target binary.

### Important symbols / configuration
- Shebang: `#!/bin/sh` (POSIX shell execution).
- `test -e rootfs || mkdir rootfs`
  - Ensures a `rootfs` directory exists before build/fuzz steps.
- `./configure CC=hfuzz-clang CPPFLAGS='-D FUZZER' CFLAGS="-ggdb3"`
  - `CC=hfuzz-clang`: uses Honggfuzz-compatible compiler wrapper/instrumentation.
  - `CPPFLAGS='-D FUZZER'`: enables compile-time `FUZZER` code paths.
  - `CFLAGS="-ggdb3"`: full debug symbols for diagnosis/crash triage.
- `make`
  - Builds project and fuzz target(s) with above flags.
- `honggfuzz --verifier --timeout 10 --linux_perf_instr --threads 4 -i testcases -- tests/tests_libcrun_fuzzer`
  - Uses input corpus `testcases`.
  - Fuzzes target executable `tests/tests_libcrun_fuzzer`.
  - Key runtime knobs: verifier mode, 10s timeout, perf-based instrumentation, 4 threads.

### Dependencies
- Build tooling: `./configure`, `make`.
- Fuzzing toolchain: `honggfuzz`, `hfuzz-clang`.
- Project target binary: `tests/tests_libcrun_fuzzer` (must be produced by build).
- Seed corpus directory: `testcases`.

### Integration role
Lives under `contrib/`, so likely a developer-oriented workflow script (not core runtime path). It bridges local source build configuration and repeatable fuzz execution for `libcrun` fuzz target testing.

### Risks / caveats
- No strict shell safety flags (`set -euo pipefail`), so partial failures may be less obvious.
- Assumes required tools are installed and on `PATH`; no preflight checks.
- Creates/uses local `rootfs` and `testcases` implicitly; environment-sensitive.
- Fixed `--threads 4` and `--timeout 10` may be suboptimal across systems/workloads.
- Commented privilege helper (`systemd-run ... become-root`) suggests some setups may require elevated or namespaced execution, but script does not enforce/validate this.

### Study notes
- Verify what `-D FUZZER` gates inside source to understand coverage differences from normal builds.
- Inspect `tests/tests_libcrun_fuzzer` implementation to map input format expectations.
- Compare with any other fuzz scripts (`AFL/libFuzzer`) for shared corpus and sanitizer strategy.
- Consider hardening script for reproducibility: dependency checks, explicit output dirs, optional sanitizer flags, and fail-fast behavior.

