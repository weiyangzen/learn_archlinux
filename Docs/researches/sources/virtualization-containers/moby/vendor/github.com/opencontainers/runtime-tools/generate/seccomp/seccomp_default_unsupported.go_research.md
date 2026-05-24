# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go

Source group: `group-033869-5786a1b15380`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/consts.go`
- Purpose: Defines internal string tokens used by rule merge logic.
- Important symbols: `seccompOverwrite`, `seccompAppend`, `nothing`.
- Dependencies: None.
- Integration role: Shared decision outputs between compare/parse paths.
- Risks: Stringly-typed control flow (`"overwrite:<idx>"`) is fragile across callers.
- Study notes: Small but central to `decideCourseOfAction` + `ParseSyscallFlag`.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_action.go`
- Purpose: Parses syscall/default action CLI-style inputs and mutates `rspec.LinuxSeccomp`.
- Important symbols/config:
  - `SyscallOpts` carries syscall rule pieces.
  - `ParseSyscallFlag` builds a new `LinuxSyscall`, then append/overwrite/no-op via `decideCourseOfAction`.
  - `actions` map: `"allow"|"errno"|"kill"|"trace"|"trap"` -> OCI seccomp actions.
  - `ParseDefaultAction` also removes matching rules; `ParseDefaultActionForce` does not.
- Dependencies:
  - `parseArguments`, `decideCourseOfAction`, `RemoveAllMatchingRules`.
  - OCI runtime spec types from `specs-go`.
- Integration role: Main mutation entrypoint for adding/removing-effective syscall policy in generated seccomp configs.
- Risks:
  - `action, _ := parseAction(arguments[0])` drops parse error; bad action can silently become empty action value.
  - Decision encoding as split strings (`"overwrite:idx"`) is brittle.
  - Typo names (`descison`, `delimDescison`) reduce maintainability.
- Study notes: Behavior depends heavily on compare helpers; review with `syscall_compare.go`.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_architecture.go`
- Purpose: Parses `--arch`-style input and appends OCI arch identifiers to seccomp config.
- Important symbols/config:
  - `parseArch` map of accepted architecture strings to `rspec.Arch`.
  - De-dup logic in `ParseArchitectureFlag`.
- Dependencies: `specs-go` arch constants.
- Integration role: Controls seccomp `Architectures` field consistency.
- Risks:
  - Strict exact-key matching (no normalization/case-folding).
  - Linear de-dup scan (fine for small lists).
- Study notes: Accepted keys include multiple MIPS/PARISC/PPC/S390 variants.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_arguments.go`
- Purpose: Parses optional syscall argument filter tuple into `[]LinuxSeccompArg`.
- Important symbols/config:
  - Accepts either no filter (`numberOfArgs == 1`) or one filter (`numberOfArgs == 5` excluding action).
  - `parseOperator` supports `NE/LT/LE/EQ/GE/GT/ME`.
- Dependencies: `strconv`, OCI seccomp arg/operator types.
- Integration role: Converts textual flags into typed seccomp argument predicates.
- Risks:
  - Only one arg filter supported; cannot express multiple arg constraints.
  - Integer parsing is base-10 only; hex-like inputs fail.
- Study notes: Returned empty slice is non-nil (`[]{} `), which matters for DeepEqual semantics elsewhere.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_remove.go`
- Purpose: Removes syscall rules (specific names list, all rules, or all by action).
- Important symbols/config:
  - `RemoveAction(arguments string, config *LinuxSeccomp)` removes rules whose `Names` exactly match split input.
  - `RemoveAllSeccompRules` resets syscall list.
  - `RemoveAllMatchingRules` iterates by action and calls `RemoveAction`.
- Dependencies: `reflect.DeepEqual`, `strings`.
- Integration role: Cleanup path used when default action changes and by explicit remove operations.
- Risks:
  - Slice mutation during range iteration can skip entries.
  - Exact `DeepEqual` on `Names` is order-sensitive and requires exact full list match.
  - `RemoveAllMatchingRules` removes while iterating current slice, compounding skip risk.
- Study notes: Nil-config checks are present and return explicit errors.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default.go`
- Purpose: Builds default OCI seccomp profile (default action + architecture set + syscall allowlist), including capability/arch conditionals.
- Important symbols/config:
  - `arches()` maps host `runtime.GOARCH` to compatible seccomp architecture list.
  - `DefaultProfile(rs *rspec.Spec)` returns `*rspec.LinuxSeccomp` with `DefaultAction: ActErrno`.
  - Large baseline allowlist + special `personality` arg-constrained rules.
  - Capability-conditional additions (`CAP_SYS_ADMIN`, `CAP_SYS_PTRACE`, etc.).
  - Non-`CAP_SYS_ADMIN` restricted `clone` masked rule using `CloneNew*` constants.
  - Arch-specific syscall additions (`arch_prctl`, `modify_ldt`, s390 extras).
- Dependencies:
  - `runtime` for host arch.
  - OCI spec structs.
  - `CloneNew*` constants from build-tagged files.
- Integration role: Canonical generated default seccomp policy template used by runtime-tools consumers.
- Risks:
  - Potential nil dereference if `rs`, `rs.Process`, or capabilities fields are absent.
  - Capability map iteration order is random; syscall rule order may be non-deterministic.
  - Hardcoded s390 clone mask value (`2080505856`) is opaque.
- Study notes: Includes newer calls like Landlock syscalls; policy breadth is intentionally large allowlist under errno-default model.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_linux.go`
- Purpose: Linux-only source of namespace clone flag constants.
- Important symbols/config: `CloneNewIPC/Net/NS/PID/User/UTS/Cgroup` from `golang.org/x/sys/unix`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Supplies correct platform constants for clone-mask seccomp rules.
- Risks: Minimal; tied to upstream syscall constant definitions.
- Study notes: Guarded by `//go:build linux`.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go`
- Purpose: Non-Linux fallback constants for `CloneNew*`.
- Important symbols/config: Hardcoded numeric values copied from linux/amd64.
- Dependencies: None.
- Integration role: Allows package compilation on non-Linux targets.
- Risks:
  - Values are reference-only and linux/amd64-specific; semantic mismatch on non-Linux is possible (though mostly compile-time compatibility path).
- Study notes: Guarded by `//go:build !linux`.

### `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/syscall_compare.go`
- Purpose: Decides whether a new syscall rule should append, overwrite existing index, or no-op.
- Important symbols/config:
  - `decideCourseOfAction(newSyscall, syscalls)` collects candidate actions then applies priority: `nothing` > `overwrite` > `append`.
  - Helpers: `sameName`, `sameAction`, `sameArgs`, `bothHaveArgs`, `onlyOneHasArgs`, etc.
- Dependencies: `reflect`, `strconv`, `strings`, OCI syscall structs.
- Integration role: Conflict-resolution engine used by `ParseSyscallFlag`.
- Risks:
  - `hasArguments` compares against a zero-value syscall using `DeepEqual`; `nil` vs empty slice differences can misclassify empty args as “has args”.
  - Same-name check requires full `Names` slice equality; does not detect overlap when multi-name rules differ in grouping.
  - String-coded return contract (`"overwrite:<idx>"`) is error-prone.
- Study notes: This file is the key determinant of idempotency and update semantics; it deserves focused tests around nil/empty args and multi-name rule sets.

