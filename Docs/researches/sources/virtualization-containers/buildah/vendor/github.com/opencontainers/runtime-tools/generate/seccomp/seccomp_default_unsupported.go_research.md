# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go

Source group: `group-027801-1a0428a273f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/consts.go`
- **Purpose:** Defines internal decision tokens used by seccomp rule-merging logic.
- **Important symbols/configuration:** `seccompOverwrite`, `seccompAppend`, `nothing`.
- **Dependencies:** None.
- **Integration role:** Shared constants consumed by syscall comparison and parse/update flows.
- **Risks:** Stringly-typed control flow; typos in token values would silently break behavior.
- **Study notes:** Treat as internal enum substitute; trace usages in `ParseSyscallFlag` and `decideCourseOfAction`.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_action.go`
- **Purpose:** Parses syscall/default-action CLI-like options into OCI `LinuxSeccomp` structures and applies merge/update behavior.
- **Important symbols/configuration:** `SyscallOpts`, `ParseSyscallFlag`, `ParseDefaultAction`, `ParseDefaultActionForce`, `actions` map, `newSyscallStruct`.
- **Dependencies:** `runtime-spec/specs-go`; local helpers `parseArguments`, `decideCourseOfAction`, `RemoveAllMatchingRules`.
- **Integration role:** Main entry point for turning user input into seccomp syscall rules and default policy updates.
- **Risks:** `parseAction` error is ignored in `ParseSyscallFlag` (`action, _ := ...`), so invalid action may propagate incorrectly; overwrite index parsing relies on decision-string format.
- **Study notes:** Decision pipeline is: normalize args → parse action/args → construct `LinuxSyscall` → choose append/overwrite/nothing.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_architecture.go`
- **Purpose:** Parses `--arch`-style input and appends recognized architecture constants to seccomp config.
- **Important symbols/configuration:** `ParseArchitectureFlag`, `parseArch`, architecture map (`amd64`, `arm64`, `s390x`, etc.).
- **Dependencies:** `runtime-spec/specs-go`.
- **Integration role:** Architecture whitelisting extension for generated seccomp profile.
- **Risks:** Exact string matching only; no case/alias normalization beyond explicit map entries.
- **Study notes:** Duplicate suppression is manual linear scan over `config.Architectures`.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_arguments.go`
- **Purpose:** Parses syscall argument constraints into OCI `LinuxSeccompArg`.
- **Important symbols/configuration:** `parseArguments`, `parseOperator`, operator map (`NE`, `LT`, `LE`, `EQ`, `GE`, `GT`, `ME`).
- **Dependencies:** `strconv`, `runtime-spec/specs-go`.
- **Integration role:** Converts textual index/value/operator constraints used by `ParseSyscallFlag`.
- **Risks:** Strict arity expectations (`1` or `5` tokens) and strict decimal parsing; operator matching is case-sensitive.
- **Study notes:** Input shape assumes first token is syscall name, so “no-arg syscall” is represented as one-token slice.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_remove.go`
- **Purpose:** Removes selected syscall rules, all rules, or all rules matching an action.
- **Important symbols/configuration:** `RemoveAction`, `RemoveAllSeccompRules`, `RemoveAllMatchingRules`.
- **Dependencies:** `reflect.DeepEqual`, `strings`, `runtime-spec/specs-go`.
- **Integration role:** Cleanup/rewrite support when changing default action or editing rule sets.
- **Risks:** Slice mutation during iteration can skip elements; matching uses exact `Names` slice equality/order, which is brittle.
- **Study notes:** `RemoveAllMatchingRules` delegates to `RemoveAction` by joining names with commas, then re-splitting.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default.go`
- **Purpose:** Builds the default seccomp profile (default-deny via `ActErrno`, large allowlist plus conditional allowances).
- **Important symbols/configuration:** `arches()`, `DefaultProfile`, capability-driven syscall additions, clone namespace mask rule, architecture-specific syscall additions.
- **Dependencies:** `runtime`, `runtime-spec/specs-go`, clone flag constants from build-tagged files.
- **Integration role:** Baseline profile generator used when no custom profile is supplied.
- **Risks:** Assumes `rs`, `rs.Process`, and capability sets are present; nil pointers can panic. Profile behavior is highly sensitive to capability contents and host `GOARCH`.
- **Study notes:** Key policy model is “broad allowlist + capability gates + constrained clone when no `CAP_SYS_ADMIN`”.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_linux.go`
- **Purpose:** Linux-only source of clone namespace constants from kernel values.
- **Important symbols/configuration:** `CloneNewIPC`, `CloneNewNet`, `CloneNewNS`, `CloneNewPID`, `CloneNewUser`, `CloneNewUTS`, `CloneNewCgroup`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Supplies accurate bitmask values used in clone-argument filtering in default profile generation.
- **Risks:** If upstream kernel/constants evolve, vendored values depend on `x/sys/unix` update cadence.
- **Study notes:** Build tag ensures these are used only on Linux builds.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go`
- **Purpose:** Non-Linux fallback constants for clone flags.
- **Important symbols/configuration:** Same `CloneNew*` names, hardcoded reference values.
- **Dependencies:** None.
- **Integration role:** Lets package compile on non-Linux platforms.
- **Risks:** Values are reference copies (linux/amd64), not platform-authoritative; safe mostly for build compatibility, not runtime enforcement on non-Linux.
- **Study notes:** Guarded by `!linux` build tag.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/syscall_compare.go`
- **Purpose:** Determines whether a new syscall rule should append, overwrite existing, or do nothing.
- **Important symbols/configuration:** `decideCourseOfAction`, helper predicates (`identical`, `sameName`, `sameAction`, `sameArgs`, arg-presence helpers).
- **Dependencies:** `reflect`, `strconv`, `strings`, `runtime-spec/specs-go`, decision constants from `consts.go`.
- **Integration role:** Core merge/conflict-resolution engine called by `ParseSyscallFlag`.
- **Risks:** Decision protocol encoded as strings (`"overwrite:<idx>"`) is brittle; complex branch matrix may yield unintuitive precedence in edge cases.
- **Study notes:** Priority order is explicit: `nothing` > `overwrite` > `append`; this prevents duplicate-equivalent rules from being added.

