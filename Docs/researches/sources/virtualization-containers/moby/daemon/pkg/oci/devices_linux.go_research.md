# Research: sources/virtualization-containers/moby/daemon/pkg/oci/devices_linux.go

Source group: `group-032628-44db0502ad89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/pkg/oci/defaults.go`

- **Purpose**: Defines baseline OCI specs and default environment/path behavior for Linux vs Windows containers, including default mounts, namespaces, capabilities, device cgroup whitelist/denylist, and masked/read-only kernel paths.
- **Important symbols/configuration**:
  - `DefaultPathEnv(os string)`: returns empty for Windows, Unix path list otherwise.
  - `DefaultSpec()`, `DefaultWindowsSpec()`, `DefaultLinuxSpec()`: platform-specific spec constructors.
  - `defaultLinuxMaskedPaths`: `sync.OnceValue` cached computation of masked paths, with dynamic CPU thermal-throttle path detection.
  - Linux defaults include `TimeNamespace`, default caps from `caps.DefaultCapabilities()`, and device cgroup defaults (`Allow: false` then specific allowed character devices).
- **Dependencies**:
  - `runtime` for host GOOS switch.
  - Internal `platform.PossibleCPU()` and `caps.DefaultCapabilities()`.
  - OCI runtime types from `opencontainers/runtime-spec/specs-go`.
  - `os.Stat` and `fmt.Sprintf` for runtime path probing.
- **Integration role**: Central seed spec used before higher-level daemon/runtime layers add user config (mounts, limits, seccomp, namespaces, devices). Security posture is heavily shaped here.
- **Risks**:
  - Security regressions if masked/read-only paths or device defaults are relaxed.
  - Runtime compatibility drift across Linux kernel/container runtime versions (e.g., namespace availability like time namespace).
  - Windows path default intentionally blank; behavior depends on downstream runtime defaults.
- **Study notes**:
  - Comments reference GHSA advisories and BuildKit/containerd alignment TODOs; those indicate known policy divergence points worth tracing in adjacent code.

## `sources/virtualization-containers/moby/daemon/pkg/oci/devices_linux.go`

- **Purpose**: Resolves user-provided device paths into OCI Linux device entries plus matching cgroup permission rules.
- **Important symbols/configuration**:
  - `DevicesFromPath(pathOnHost, pathInContainer, cgroupPermissions)`.
  - Symlink resolution via `filepath.EvalSymlinks`.
  - Handles single device node or recursive directory walk (`filepath.WalkDir`) collecting device nodes.
  - `deviceCgroup(...)` helper converts `specs.LinuxDevice` to `specs.LinuxDeviceCgroup` with `Allow: true`.
- **Dependencies**:
  - `containerd/pkg/oci.DeviceFromPath` + `ErrNotADevice`.
  - stdlib filesystem/path packages.
  - OCI spec types.
- **Integration role**: Bridge from Docker `--device`-style host paths to OCI `Linux.Devices` and `Linux.Resources.Devices` entries consumed by runtime/cgroup enforcement.
- **Risks**:
  - `WalkDir` callback ignores traversal errors (`_ error`), potentially hiding incomplete device discovery.
  - `strings.Replace(..., 1)` assumes expected prefix mapping; unusual path shapes/symlinked trees could produce surprising container paths.
  - Partial success behavior (some devices found, others skipped) is silent.
- **Study notes**:
  - Follow how caller validates `cgroupPermissions`; this function does not parse or sanitize permission string.

## `sources/virtualization-containers/moby/daemon/pkg/oci/fuzz_test.go`

- **Purpose**: Fuzzes `AppendDevicePermissionsFromCgroupRules` for robustness against malformed/random inputs.
- **Important symbols/configuration**:
  - `FuzzAppendDevicePermissionsFromCgroupRules`.
  - Uses `go-fuzz-headers` to generate up to 40 random `specs.LinuxDeviceCgroup` seed entries and random rule slices.
- **Dependencies**:
  - Go native fuzzing (`testing.F`).
  - `github.com/AdaLogics/go-fuzz-headers`.
- **Integration role**: Hardens parser path against panics/crashes when device cgroup rules come from untrusted or buggy input chains.
- **Risks**:
  - Does not assert semantic correctness, only safety/stability.
  - Coverage depends on fuzz corpus and runtime budget.
- **Study notes**:
  - Good complement to table tests in `oci_test.go`; one checks expected behavior, this checks parser resilience.

## `sources/virtualization-containers/moby/daemon/pkg/oci/namespaces.go`

- **Purpose**: Small namespace utilities for OCI specs: remove a namespace type and query namespace path by type.
- **Important symbols/configuration**:
  - `RemoveNamespace(s, nsType)`: removes first matching namespace entry.
  - `NamespacePath(s, nsType)`: returns first matching namespace path and `ok`.
- **Dependencies**:
  - OCI spec namespace types.
- **Integration role**: Used by spec mutation flows when enabling/disabling namespace modes (host/shared/private) and when inspecting existing namespace bindings.
- **Risks**:
  - `NamespacePath` does not guard `s.Linux == nil`; callers must ensure non-nil Linux struct.
  - Only first match is handled; duplicate namespace entries (if ever produced) are not fully normalized.
- **Study notes**:
  - Removal logic preserves order of remaining namespaces; useful when comparing expected spec diffs in tests.

## `sources/virtualization-containers/moby/daemon/pkg/oci/oci.go`

- **Purpose**: Parses textual cgroup device rules into OCI `LinuxDeviceCgroup` permission entries appended to existing defaults.
- **Important symbols/configuration**:
  - `deviceCgroupRuleRegex = "^([acb]) ([0-9]+|\\*):([0-9]+|\\*) ([rwm]{1,3})$"`.
  - `AppendDevicePermissionsFromCgroupRules(devPermissions, rules)`.
  - Wildcard `*` is translated to `-1` for major/minor.
- **Dependencies**:
  - Internal `lazyregexp`.
  - `strconv.ParseInt`.
  - OCI spec types.
- **Integration role**: Converts daemon/user rule strings into runtime-enforceable cgroup device ACL entries.
- **Risks**:
  - Regex allows any ordering/duplication of `rwm` chars (`mw`, `rr`, etc.) because it only checks character set/length.
  - Uses `FindAllStringSubmatch(..., -1)` where single-match API would be simpler; functional but less direct.
  - Returns on first invalid rule; mixed valid+invalid input yields all-or-error behavior.
- **Study notes**:
  - Comment notes uncertainty around `"a"` semantics; implementation currently treats `"a"` like other typed entries rather than special short form.

## `sources/virtualization-containers/moby/daemon/pkg/oci/oci_test.go`

- **Purpose**: Table-driven unit coverage for cgroup device rule parsing/validation.
- **Important symbols/configuration**:
  - `TestAppendDevicePermissionsFromCgroupRules`.
  - Extensive negative-format cases (spacing, type, colon, negatives, permission syntax, integer overflow).
  - Positive cases include `a/c/b`, wildcards, and permission subsets.
- **Dependencies**:
  - `gotest.tools/v3/assert`.
  - OCI spec structs for expected output comparison.
- **Integration role**: Locks parser behavior and error messages, reducing accidental compatibility/security regressions in rule parsing.
- **Risks**:
  - Tests encode exact error strings; refactors that improve messaging can break tests.
  - No multi-rule sequence case asserting append behavior across several valid entries in one call.
- **Study notes**:
  - Combined with fuzz test, this provides both spec-level determinism and malformed-input robustness.

## `sources/virtualization-containers/moby/daemon/pkg/oci/seccomp_test.go`

- **Purpose**: Validates seccomp profile loading against default Linux spec for fixture profiles and generated default profile.
- **Important symbols/configuration**:
  - Build tag `//go:build linux` (Linux-only).
  - `TestSeccompLoadProfile` over fixture JSON files.
  - `TestSeccompLoadDefaultProfile` marshals `seccomp.DefaultProfile()` then loads it.
- **Dependencies**:
  - `github.com/moby/profiles/seccomp`.
  - Local `fixtures/*.json`.
  - `DefaultLinuxSpec()` from same package.
- **Integration role**: Guards compatibility between OCI base spec shape and seccomp profile parser/application logic.
- **Risks**:
  - Tests only parse/load; they do not validate effective syscall enforcement behavior.
  - Fixture set may lag new seccomp schema/runtime changes.
- **Study notes**:
  - Useful entry point for tracing seccomp integration: profile source -> load/merge into OCI spec -> runtime consumption.

