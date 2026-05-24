# Research: sources/virtualization-containers/moby/daemon/pkg/oci/fixtures/default-old-format.json

Source group: `group-032630-f9aa56793374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/pkg/oci/fixtures/default-old-format.json`
- **Purpose**: Legacy seccomp fixture representing an older profile schema for OCI/Moby tests; deny-by-default (`SCMP_ACT_ERRNO`) with explicit syscall allowlist.
- **Important symbols/configuration**: Uses top-level `architectures` (x86_64/x86/x32) and per-entry `name` (single syscall), `action`, `args`. Includes argument-filtered rules for `personality` and `clone` (`SCMP_CMP_MASKED_EQ` mask `2080505856`).
- **Dependencies**: Depends on seccomp/libseccomp constants (`SCMP_*`) and consumers that still parse old schema (`name` vs newer `names`, no `includes`/`excludes` blocks).
- **Integration role**: Acts as compatibility/regression test input to ensure parser/runtime can still accept old profile shape and semantics.
- **Risks**: Narrow architecture coverage; missing modern syscall variants (notably many `*_time64` forms); potential drift from current runtime behavior if used beyond fixture testing.
- **Study notes**: Compare directly with `default.json` to identify migration differences (schema evolution + capability/arch conditionals added later).

### `sources/virtualization-containers/moby/daemon/pkg/oci/fixtures/default.json`
- **Purpose**: Main modern default seccomp fixture for Moby OCI handling; comprehensive allowlist under deny-by-default policy.
- **Important symbols/configuration**: Uses `archMap` + `subArchitectures`; syscall groups via `names`; conditional gating via `includes`/`excludes` on `arches`, `caps`, and `minKernel`; many time64/syscall-era additions; special-case `clone` rules including s390 argument-order variant; capability-gated privileged syscalls (e.g., `CAP_SYS_ADMIN`, `CAP_SYS_MODULE`, `CAP_SYS_PTRACE`).
- **Dependencies**: Requires parser support for modern schema fields (`archMap`, `includes`, `excludes`, grouped names, nullable `args`); aligned with Linux capability model and seccomp argument filtering semantics.
- **Integration role**: Canonical baseline profile fixture used to validate generation/parsing/application logic across architectures and privilege sets.
- **Risks**: High maintenance surface as kernels/syscalls evolve; conditional logic complexity can hide privilege regressions; architecture-specific quirks (e.g., s390 clone) are easy to break.
- **Study notes**: Read as policy layers: base allowlist, then capability/arch/kernel-conditioned expansions; verify tests cover each conditional branch, especially `clone`, `ptrace`, and capability-gated admin syscalls.

### `sources/virtualization-containers/moby/daemon/pkg/oci/fixtures/example.json`
- **Purpose**: Minimal illustrative seccomp profile fixture demonstrating basic structure and argument filtering.
- **Important symbols/configuration**: `defaultAction: SCMP_ACT_ERRNO`; allows only `clone` (masked-arg constrained), `open`, and `close`; uses old-style per-entry `name`.
- **Dependencies**: Depends on basic seccomp profile parsing and `SCMP_CMP_MASKED_EQ` handling.
- **Integration role**: Lightweight sample for unit tests/docs/examples where full default profile is unnecessary.
- **Risks**: Not representative of production-safe container syscall set; mixing example with real defaults could cause severe functional breakage.
- **Study notes**: Useful as a “smallest reproducible profile” when debugging parser behavior or argument-comparator logic.

