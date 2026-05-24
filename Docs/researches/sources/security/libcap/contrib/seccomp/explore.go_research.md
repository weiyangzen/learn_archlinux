# Research: sources/security/libcap/contrib/seccomp/explore.go

Source group: `group-026756-879aa482beb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/contrib/seccomp/.gitignore`
- **Purpose:** Keeps local build artifacts and module lock output out of VCS for this demo tool.
- **Important entries:** `explore` (compiled binary), `go.sum` (dependency checksum file).
- **Dependencies/config:** Implies this directory is built locally (`go build`) and may regenerate module metadata (`go mod tidy`).
- **Integration role:** Supports a clean `contrib/seccomp` example workflow without polluting the repo.
- **Risks:** Ignoring `go.sum` reduces reproducibility and supply-chain traceability for collaborators/CI.
- **Study notes:** This is a demo-oriented hygiene choice, not a hardened Go module practice.

## `sources/security/libcap/contrib/seccomp/Makefile`
- **Purpose:** Defines build/test/cleanup lifecycle for the `explore` seccomp experiment.
- **Important targets/symbols:** `all`, `go.sum`, `explore`, `test`, `sudotest`, `clean`.
- **Dependencies/config:** Uses Go toolchain commands (`go mod tidy`, `go build`); `sudotest` requires `sudo` and kernel seccomp support.
- **Integration role:** Operational wrapper for quickly reproducing runtime behaviors described in `explore.go`.
- **Risks:** `test` is intentionally non-functional; real checks depend on privileged `sudotest`, so CI portability is weak.
- **Study notes:** The scripted “expected failure observed” checks assert seccomp enforcement behavior rather than unit-test logic.

## `sources/security/libcap/contrib/seccomp/explore.go`
- **Purpose:** Demonstrates seccomp filter installation and interaction with `PR_SET_NO_NEW_PRIVS`, including thread-scoping behavior and optional libcap `psx` path.
- **Important symbols/configuration:**
  - Flags: `--psx`, `--delays`, `--kill`, `--errno`.
  - Core constants: seccomp return actions (`seccompRetAllow`, `seccompRetErrno`, `seccompRetTrap`, `seccompRetKillProcess`), syscall numbers (`sysSeccomp=317` for x86_64).
  - Filter builders: `validateArchitecture`, `examineSyscall`, `disallowSyscall`, `trapOnSyscall`, `allGood`.
  - Execution helpers: `prctl`, `SeccompSetModeFilter`, `lockProcessThread`, `applyPolicy`.
- **Dependencies:** Standard Go runtime/syscall/unsafe packages plus `kernel.org/.../libcap/psx` for cross-thread syscall invocation mode.
- **Integration role:** Self-contained experimental executable under `contrib`; not a general reusable library API.
- **Risks:**
  - Architecture/syscall assumptions are hardcoded for x86_64 (`sysSeccomp`, `auditArchX86_64`), limiting portability.
  - Multiple “HACK” comments indicate partial understanding of BPF offsets/arch constants.
  - Uses raw syscalls and thread pinning; behavior is sensitive to runtime scheduling and kernel semantics.
  - Requires elevated privileges for typical runs, increasing operational friction.
- **Study notes:** Key learning axis is thread semantics: without `psx`, code intentionally manipulates OSThread selection to expose `NO_NEW_PRIVS` per-thread implications before TSYNC seccomp mirroring.

## `sources/security/libcap/contrib/seccomp/go.mod`
- **Purpose:** Defines this directory as an independent Go module for the `explore` demo.
- **Important symbols/config:** `module explore`, `go 1.16`, `require .../psx v1.2.78`.
- **Dependencies:** Pins libcap `psx` module version used by `--psx` mode.
- **Integration role:** Isolates experiment dependency management from the rest of libcap sources.
- **Risks:** With `go.sum` ignored, dependency integrity data is not committed by default.
- **Study notes:** `go 1.16` aligns with source comments about reliability of Go versions for this seccomp/psx behavior.

