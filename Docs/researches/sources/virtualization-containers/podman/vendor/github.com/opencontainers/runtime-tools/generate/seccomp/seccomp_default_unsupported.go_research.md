# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go

Source group: `group-035430-745c04830595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/consts.go`
- Purpose: Defines internal decision tokens used when reconciling syscall-rule updates.
- Important symbols/configuration: `seccompOverwrite`, `seccompAppend`, `nothing`.
- Dependencies: None.
- Integration role: Shared constants consumed by rule-resolution logic (`parse_action.go`, `syscall_compare.go`).
- Risks: Stringly-typed control flow; typos in matching code paths would silently change behavior.
- Study notes: These are internal workflow states, not OCI seccomp actions.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_action.go`
- Purpose: Parses syscall/action inputs and mutates `LinuxSeccomp` (`DefaultAction` and `Syscalls`).
- Important symbols/configuration: `SyscallOpts`, `ParseSyscallFlag`, `ParseDefaultAction`, `ParseDefaultActionForce`, `actions` map (`allow|errno|kill|trace|trap`), `argsAreEmpty`.
- Dependencies: `specs-go` seccomp types, `parseArguments`, `decideCourseOfAction`, `RemoveAllMatchingRules`, `strconv`, `strings`.
- Integration role: Main “apply user seccomp rule change” entrypoint used by generator/CLI layers.
- Risks: `ParseSyscallFlag` ignores `parseAction` error (`action, _ := ...`), so invalid action can propagate as empty action; typo variables (`descison`) reduce maintainability.
- Study notes: Supports only 2-form syscall updates (action+name) or 6-form (with one argument filter tuple).

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_architecture.go`
- Purpose: Parses `--arch`-style input and appends OCI arch identifiers to seccomp config.
- Important symbols/configuration: `ParseArchitectureFlag`, `parseArch`, static string→`rspec.Arch` map.
- Dependencies: `specs-go` arch constants.
- Integration role: Architecture enrichment for generated seccomp profiles.
- Risks: Strict string matching; no normalization for aliases/case beyond exact map keys.
- Study notes: Deduplicates by linear scan before append.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_arguments.go`
- Purpose: Parses optional syscall argument filters into `[]LinuxSeccompArg`.
- Important symbols/configuration: `parseArguments`, `parseOperator`; operator codes `NE/LT/LE/EQ/GE/GT/ME`.
- Dependencies: `strconv`, `specs-go`.
- Integration role: Converts CLI-style argument tokens into OCI seccomp arg constraints.
- Risks: Only supports zero args or exactly one arg-filter tuple (index/value/valueTwo/op); malformed count fails hard.
- Study notes: `delimArgs[0]` is syscall name placeholder; parsing begins at index/value positions.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/parse_remove.go`
- Purpose: Removes seccomp syscall rules (specific, all, or action-matching).
- Important symbols/configuration: `RemoveAction`, `RemoveAllSeccompRules`, `RemoveAllMatchingRules`.
- Dependencies: `reflect`, `strings`, `specs-go`.
- Integration role: Cleanup/normalization path when changing defaults or pruning rules.
- Risks: Slice mutation during `range` can skip candidates; removal matches exact `Names` slice equality (order-sensitive and exact-length).
- Study notes: Nil-config guard exists and returns explicit errors.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default.go`
- Purpose: Builds the default OCI seccomp profile and capability/architecture-conditional allowlist.
- Important symbols/configuration: `arches()`, `DefaultProfile(rs *rspec.Spec)`, `DefaultAction: ActErrno`, large baseline syscall allowlist, `personality` arg-constrained rules, capability-driven syscall additions, clone namespace mask rule.
- Dependencies: `runtime`, `specs-go`, clone constants from platform-specific files.
- Integration role: Core default policy constructor used when creating container runtime specs.
- Risks: Assumes `rs`, `rs.Process`, and capability slices are non-nil; potential panic if caller provides partial spec. Security sensitivity is high because capability logic broadens allowed syscalls. Arch-specific clone handling is subtle.
- Study notes: If `CAP_SYS_ADMIN` absent, allows `clone` only with masked namespace flags; additional arch-specific syscall allowances are appended per `runtime.GOARCH`.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_linux.go`
- Purpose: Linux build-specific binding of namespace clone constants to kernel values.
- Important symbols/configuration: `CloneNewIPC/Net/NS/PID/User/UTS/Cgroup` mapped to `unix.CLONE_*`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Supplies correct runtime bitmasks for `DefaultProfile` clone-argument filters.
- Risks: Tied to Linux-specific syscall ABI expectations.
- Study notes: Enabled only with `//go:build linux`.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/seccomp_default_unsupported.go`
- Purpose: Non-Linux fallback definitions for clone flag constants.
- Important symbols/configuration: Same `CloneNew*` constants as hex literals.
- Dependencies: None.
- Integration role: Keeps package buildable on non-Linux platforms.
- Risks: Values are documented as copied from linux/amd64 and are reference-only; not authoritative for non-Linux kernels.
- Study notes: Enabled only with `//go:build !linux`.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-tools/generate/seccomp/syscall_compare.go`
- Purpose: Decides whether a new syscall rule should append, overwrite an existing rule, or be ignored.
- Important symbols/configuration: `decideCourseOfAction`, helpers `sameName/sameAction/sameArgs/hasArguments/...`; priority ordering `nothing` > `overwrite` > `append`.
- Dependencies: `reflect`, `strconv`, `strings`, `fmt`, `specs-go`.
- Integration role: Conflict-resolution engine used by `ParseSyscallFlag` before mutating `config.Syscalls`.
- Risks: Complex branch matrix can be hard to reason about; string-encoded return protocol (`"overwrite:<idx>"`) is brittle; heavy `reflect.DeepEqual` use may hide semantic equivalence issues.
- Study notes: If no same-name rule exists, always appends; identical rule short-circuits via `nothing`.

