# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go

Source group: `group-028940-0080014a6f49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/consts.go`
- **Purpose:** Defines internal decision tokens used by seccomp rule-merge logic.
- **Important symbols/config:** `seccompOverwrite`, `seccompAppend`, `nothing`.
- **Dependencies:** None (package-local constants).
- **Integration role:** Shared string protocol between rule comparison (`decideCourseOfAction`) and rule application (`ParseSyscallFlag`).
- **Risks:** Stringly-typed control flow is fragile; typos are not compiler-checked.
- **Study notes:** Good candidate to replace with typed enum-like constants or iota-based mode.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_action.go`
- **Purpose:** Parses syscall action/default action inputs and mutates `rspec.LinuxSeccomp`.
- **Important symbols/config:**
  - `SyscallOpts` input shape.
  - `ParseSyscallFlag`, `ParseDefaultAction`, `ParseDefaultActionForce`.
  - `actions` map (`allow|errno|kill|trace|trap`).
  - `newSyscallStruct`, `argsAreEmpty`.
- **Dependencies:**
  - `rspec` types from `runtime-spec/specs-go`.
  - Local helpers: `parseArguments`, `decideCourseOfAction`, `RemoveAllMatchingRules`.
  - `strings`, `strconv`, `fmt`.
- **Integration role:** Main write-path for adding/updating seccomp syscall rules and setting default action.
- **Risks:**
  - `action, _ := parseAction(...)` drops parse errors; invalid action may propagate incorrectly.
  - Decision encoding uses colon-delimited strings (`overwrite:<idx>`), coupling to parser logic.
  - Assumes only 2 or 6 effective syscall args paths; extensibility is limited.
- **Study notes:** Verify callers validate `SyscallOpts.Action` before this function; error handling around `parseAction` should be audited first.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_architecture.go`
- **Purpose:** Parses `--arch`-style input and appends normalized OCI arch enum to seccomp config.
- **Important symbols/config:** `ParseArchitectureFlag`, `parseArch`, `arches` map of string->`rspec.Arch`.
- **Dependencies:** `rspec` arch constants, `fmt`.
- **Integration role:** User-input normalization for architecture filters in seccomp profiles.
- **Risks:**
  - Case-sensitive keys; no normalization (`AMD64` fails).
  - No alias coverage beyond listed values.
- **Study notes:** Check upstream CLI UX expectations for accepted arch spellings/case.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_arguments.go`
- **Purpose:** Parses conditional syscall argument filters into `[]rspec.LinuxSeccompArg`.
- **Important symbols/config:** `parseArguments`, `parseOperator`; operators `NE/LT/LE/EQ/GE/GT/ME`.
- **Dependencies:** `strconv`, `fmt`, `rspec`.
- **Integration role:** Converts textual rule constraints into OCI seccomp arg predicates.
- **Risks:**
  - Strict arity contract (`1` or `5` tokens) is brittle and tightly coupled to caller token layout.
  - Numeric parsing is base-10 only; hex inputs rejected.
  - Only single-argument filter supported (one `LinuxSeccompArg` appended).
- **Study notes:** If richer rule syntax is needed, this is a bottleneck (multi-arg predicates unsupported).

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_remove.go`
- **Purpose:** Removes seccomp syscall rules selectively or wholesale.
- **Important symbols/config:** `RemoveAction`, `RemoveAllSeccompRules`, `RemoveAllMatchingRules`.
- **Dependencies:** `reflect`, `strings`, `fmt`, `rspec`.
- **Integration role:** Cleanup path used when default action changes and for explicit rule removal.
- **Risks:**
  - Slice mutation during `range` (`RemoveAction`) can skip entries.
  - `RemoveAllMatchingRules` iterates while indirectly mutating same slice via `RemoveAction`, risking missed deletions.
  - Equality uses exact `[]string` order (`reflect.DeepEqual`), so semantic matches with different ordering won’t remove.
- **Study notes:** High-priority correctness audit for repeated/duplicate rule names and bulk-removal behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default.go`
- **Purpose:** Builds default OCI seccomp profile (deny-by-default with large allowlist), plus capability/arch-conditional additions.
- **Important symbols/config:**
  - `arches()` maps `runtime.GOARCH` to OCI arch set.
  - `DefaultProfile(rs *rspec.Spec)` returns `*rspec.LinuxSeccomp`.
  - `DefaultAction: rspec.ActErrno`.
  - Capability-conditioned syscall allowances (`CAP_SYS_ADMIN`, `CAP_SYS_PTRACE`, etc.).
  - Restricted `clone` rule when `CAP_SYS_ADMIN` absent using `CloneNew*` masks.
- **Dependencies:** `runtime`, `rspec`, clone constants from platform-specific files.
- **Integration role:** Baseline profile generator for container runtimes/tools using runtime-tools vendor code.
- **Risks:**
  - Assumes `rs`, `rs.Process`, and capability slices are valid/populated; nil dereference risk if incomplete spec.
  - Very large hardcoded syscall list may drift behind kernel evolution.
  - Security posture depends on capability interpretation and architecture-specific syscall handling.
- **Study notes:** Compare this vendored list/version against upstream runtime-tools and containerd defaults for drift/security updates.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_linux.go`
- **Purpose:** Linux build-specific binding of clone namespace flags from `x/sys/unix`.
- **Important symbols/config:** `CloneNewIPC/Net/NS/PID/User/UTS/Cgroup`.
- **Dependencies:** `golang.org/x/sys/unix`; `//go:build linux`.
- **Integration role:** Supplies authoritative constants for clone-flag mask checks in default profile generation.
- **Risks:** Depends on external syscall constant definitions staying aligned with kernel headers.
- **Study notes:** Straightforward shim; mainly relevant for portability/build tagging.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go`
- **Purpose:** Non-Linux fallback constants for clone flags to keep package buildable.
- **Important symbols/config:** Hardcoded hex values mirroring linux/amd64 reference.
- **Dependencies:** `//go:build !linux`.
- **Integration role:** Cross-platform compile support for code referencing `CloneNew*`.
- **Risks:** Constants are reference values, not platform-native truths; safe for buildability but potentially misleading if used functionally off Linux.
- **Study notes:** Intended as compatibility scaffold; runtime seccomp behavior is effectively Linux-centric.

### `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/syscall_compare.go`
- **Purpose:** Determines merge behavior when adding a syscall rule (`append`, `overwrite:<idx>`, `nothing`).
- **Important symbols/config:**
  - `decideCourseOfAction` decision engine with priority: `nothing` > `overwrite` > `append`.
  - Comparison helpers: `sameName`, `sameAction`, `sameArgs`, `identical`, argument-presence helpers.
- **Dependencies:** `reflect`, `strconv`, `strings`, `fmt`, `rspec`.
- **Integration role:** Core dedup/conflict resolution path used by `ParseSyscallFlag`.
- **Risks:**
  - Behavior encoded as free-form strings; parsing/index extraction is brittle.
  - Multiple matches accumulate actions; priority rules may hide ambiguous collisions.
  - Uses deep equality on `Names` slice, so multi-name grouping semantics are strict/order-sensitive.
- **Study notes:** This is the critical policy logic for rule mutation; unit-test coverage should be checked for edge combinations (same name + different args/actions, duplicates, grouped names).

