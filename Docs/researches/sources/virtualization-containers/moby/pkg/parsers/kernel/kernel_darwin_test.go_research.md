# Research: sources/virtualization-containers/moby/pkg/parsers/kernel/kernel_darwin_test.go

Source group: `group-032792-68bb322411a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/kernel.go`
- **Purpose:** Core, non-Windows kernel version model + parsing/comparison logic.
- **Important symbols/config:**
  - `VersionInfo {Kernel, Major, Minor, Flavor}` (exported fields).
  - `ParseRelease(release string)` parses `x.y[.z][suffix]`-style strings.
  - `CompareKernelVersion(a,b)` compares only numeric triplet (ignores `Flavor`).
  - Build tag: `//go:build !windows`.
- **Dependencies:** stdlib `fmt`, `errors`.
- **Integration role:** Shared by Unix/Darwin `GetKernelVersion` implementations; used by `CheckKernelVersion` for feature gating.
- **Risks:**
  - Parsing is permissive; unusual suffix formats can become `Flavor` with minimal validation.
  - `Flavor` ignored in comparisons, so distro-specific patchlevel semantics are lost.
- **Study notes:** `fmt.Sscanf("%d.%d%s")` split behavior is key to understanding why strings like `3.12-1-amd64` parse with `Minor=0`, `Flavor=-1-amd64`.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/kernel_darwin.go`
- **Purpose:** Darwin/macOS runtime kernel detection.
- **Important symbols/config:**
  - `GetKernelVersion()` -> `getSPSoftwareDataType()` -> `getRelease()` -> `ParseRelease()`.
  - `getRelease()` expects line containing `Kernel Version: Darwin x.y.z`.
  - Build tag: `//go:build darwin`.
- **Dependencies:** `os/exec` (`system_profiler` command), `strings`, `fmt`.
- **Integration role:** Platform adapter feeding Darwin release string into common parser.
- **Risks:**
  - Hard dependency on `system_profiler` output format/localization.
  - If `Kernel Version` line missing, returns `""` with `nil` error; failure surfaces later in `ParseRelease`, obscuring root cause.
- **Study notes:** Uses `strings.Cut` twice; first for `:`, second for `"Darwin "` tokenization.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/kernel_darwin_test.go`
- **Purpose:** Validates Darwin `getRelease()` parsing against representative `system_profiler` output.
- **Important symbols/config:** `TestGetRelease`, assertion that extracted release is `"18.7.0"`.
- **Dependencies:** `gotest.tools/v3/assert`, `testing`.
- **Integration role:** Guards parser against common output regressions.
- **Risks:**
  - Single happy-path test only; no malformed/missing-line/locale variant tests.
- **Study notes:** Test targets helper-level parsing, not command execution path.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/kernel_unix.go`
- **Purpose:** Kernel version retrieval/checking for `linux || freebsd || openbsd`.
- **Important symbols/config:**
  - `GetKernelVersion()` calls `uname()` then `ParseRelease(unix.ByteSliceToString(uts.Release[:]))`.
  - `CheckKernelVersion(k,major,minor)` returns `false` only when parsed version is older; on lookup error logs warning and returns `true`.
  - Build tag: `//go:build linux || freebsd || openbsd`.
- **Dependencies:** `golang.org/x/sys/unix`, `github.com/containerd/log`, `context`.
- **Integration role:** Runtime feature gate helper used by higher layers to conditionally enable kernel-dependent behavior.
- **Risks:**
  - Fail-open behavior (`true` on detection error) can enable features on unsupported kernels.
  - Logging uses `context.TODO()`; no caller context propagation.
- **Study notes:** Security/compatibility posture hinges on that fail-open default.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/kernel_unix_test.go`
- **Purpose:** Unit coverage for `ParseRelease` and `CompareKernelVersion`.
- **Important symbols/config:**
  - `TestParseRelease` covers many Linux-style release formats + invalid inputs and exact error text.
  - `TestCompareKernelVersion` checks ordering semantics.
  - Build tag: `//go:build !windows`.
- **Dependencies:** `testing`, `fmt`.
- **Integration role:** Defines expected parsing/comparison contract used across Unix-like implementations.
- **Risks:**
  - No tests for `CheckKernelVersion` fail-open path.
  - No FreeBSD/OpenBSD-specific release-format fixtures.
- **Study notes:** Confirms design choice that suffix/flavor is preserved but not part of ordering.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/kernel_windows.go`
- **Purpose:** Windows-specific kernel version retrieval.
- **Important symbols/config:**
  - Windows `VersionInfo` differs structurally: fields are unexported (`kvi`, `major`, `minor`, `build`).
  - `GetKernelVersion()` reads `BuildLabEx` from registry and version numbers from `windows.GetVersion()`.
- **Dependencies:** `golang.org/x/sys/windows`, `golang.org/x/sys/windows/registry`, `fmt`.
- **Integration role:** Platform adapter for Windows daemon/runtime introspection.
- **Risks:**
  - Comment notes manifest requirement for accurate `GetVersion`; mis-manifested binaries can report wrong version.
  - API shape mismatch vs non-Windows `VersionInfo` can limit cross-platform caller logic.
  - No shared compare/check helpers on Windows side.
- **Study notes:** Numeric extraction uses bit masks/shifts on `dwVersion`; keep this in mind when auditing version correctness.

## `sources/virtualization-containers/moby/pkg/parsers/kernel/uname_linux.go`
- **Purpose:** Linux `uname` wrapper returning `*unix.Utsname`.
- **Important symbols/config:** `uname()` calls `unix.Uname`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Supplies raw kernel release bytes to Unix parser path.
- **Risks:** Minimal; straightforward syscall wrapper.
- **Study notes:** File suffix `_linux.go` is the platform selector (no explicit build tag needed).

## `sources/virtualization-containers/moby/pkg/parsers/kernel/uname_unsupported.go`
- **Purpose:** Non-Linux fallback `uname()` stub.
- **Important symbols/config:**
  - Build tag: `//go:build !linux`.
  - Defines local `utsName` with `Release [65]byte`.
  - `uname()` always returns error `"kernel version detection is only available on linux"`.
- **Dependencies:** stdlib `errors`.
- **Integration role:** Allows compilation on non-Linux where Linux `unix.Utsname` wrapper is absent.
- **Risks:**
  - Message conflicts with `kernel_unix.go` supporting `freebsd/openbsd`; on those platforms `GetKernelVersion` will always fail and `CheckKernelVersion` then returns `true` (fail-open), potentially masking unsupported detection.
- **Study notes:** This file is the key cross-platform inconsistency to scrutinize if BSD support is intended.

