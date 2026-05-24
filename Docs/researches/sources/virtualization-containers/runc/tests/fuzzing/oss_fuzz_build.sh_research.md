# Research: sources/virtualization-containers/runc/tests/fuzzing/oss_fuzz_build.sh

Source group: `group-037062-86af401ad958`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/tests/fuzzing/oss_fuzz_build.sh`

### Purpose
Build script for OSS-Fuzz that defines which Go fuzz targets in `runc` are compiled in Google’s OSS-Fuzz CI environment. It is explicitly not intended for local standalone use.

### Important symbols / configuration
- `compile_go_fuzzer <package> <func> <output_binary>`  
  OSS-Fuzz-provided helper used to compile/link Go fuzzers.
- Target 1:
  - Package: `github.com/opencontainers/runc/libcontainer/user`
  - Fuzz function: `FuzzUser`
  - Output: `user_fuzzer`
- Target 2:
  - Package: `github.com/opencontainers/runc/libcontainer/configs`
  - Fuzz function: `FuzzUnmarshalJSON`
  - Output: `configs_fuzzer`

### Dependencies
- OSS-Fuzz build environment (provides `compile_go_fuzzer` and required toolchain wiring).
- Go module/package layout under `github.com/opencontainers/runc/...`.
- Existence and correct signatures of `FuzzUser` and `FuzzUnmarshalJSON`.

### Integration role
- Entry-point script consumed by OSS-Fuzz build pipeline.
- Connects `runc` fuzz test code to OSS-Fuzz artifact generation.
- Determines which fuzz binaries OSS-Fuzz will execute for ongoing crash discovery and regression detection.

### Risks / failure modes
- Running outside OSS-Fuzz will fail (missing helper function/environment contracts).
- Refactors that move/rename packages or fuzz functions break build silently until OSS-Fuzz build time.
- Limited target list means coverage is only as good as these two fuzz entrypoints.

### Study notes
- This script is declarative and minimal; real behavior is mostly in OSS-Fuzz helper internals.
- For deeper understanding, examine corresponding fuzz target implementations in:
  - `libcontainer/user` (`FuzzUser`)
  - `libcontainer/configs` (`FuzzUnmarshalJSON`)
- The linked OSS-Fuzz Go guide in comments is the key reference for expected function signatures and build semantics.

