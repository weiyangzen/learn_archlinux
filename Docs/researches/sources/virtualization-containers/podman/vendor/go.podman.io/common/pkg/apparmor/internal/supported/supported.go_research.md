# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/internal/supported/supported.go

Source group: `group-035613-758b0e9bf5d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/internal/supported/supported.go`

### Purpose
Linux-only AppArmor capability gate for Podman/common code. It determines whether AppArmor can be used and locates `apparmor_parser`, with singleton-style verifier reuse and host-state memoization.

### Important Symbols / Configuration
- `ApparmorVerifier`
  - Fields:
    - `impl verifierImpl`: injectable dependency boundary (testability via counterfeiter).
    - `parserBinaryPath string`: memoized resolved parser path.
- `NewAppArmorVerifier() *ApparmorVerifier`
  - Global singleton via `sync.Once` (`singleton`, `once`).
- `(*ApparmorVerifier) IsSupported() error`
  - Fails if:
    - rootless (`UnshareIsRootless()`),
    - AppArmor not enabled on host (`RuncIsEnabled()` -> `IsEnabledOnHost()`),
    - parser binary not found (`FindAppArmorParserBinary()`).
- `(*ApparmorVerifier) FindAppArmorParserBinary() (string, error)`
  - Resolution order:
    1. cached `parserBinaryPath`,
    2. explicit `/sbin/apparmor_parser`,
    3. `exec.LookPath("apparmor_parser")`.
- `verifierImpl` interface + `defaultVerifier`
  - Wraps external calls (`unshare.IsRootless`, host check, `os.Stat`, `exec.LookPath`).
- `isEnabledOnHost = sync.OnceValue(func() bool { ... })`
  - One-time host AppArmor probe:
    - checks `/sys/kernel/security/apparmor`,
    - reads `/sys/module/apparmor/parameters/enabled`,
    - enabled iff first byte is `'Y'`.
- Build tag: `//go:build linux` (file excluded on non-Linux).

### Dependencies
- Internal/host integration:
  - `go.podman.io/storage/pkg/unshare` (rootless detection),
  - `go.podman.io/storage/pkg/fileutils` (path existence checks).
- Stdlib:
  - `os`, `os/exec`, `filepath`, `sync`, `errors`, `fmt`.
- Logging:
  - `github.com/sirupsen/logrus` for debug path-resolution traces.
- Codegen:
  - `counterfeiter` directive for mock generation of `verifierImpl`.

### Integration Role
Acts as a preflight capability check used before AppArmor profile operations. It centralizes environmental validation (privilege mode, kernel feature availability, userspace parser presence) and avoids repeated expensive checks through memoization (`sync.Once`, `sync.OnceValue`, parser path caching).

### Risks / Edge Cases
- Typo in error string: `"AppAmor"` appears in one path (minor UX/diagnostic quality issue).
- `parserBinaryPath` cache is unsynchronized mutable field; concurrent first-time calls could race in theory (likely low impact because same value expected, but data-race tools may flag).
- Host enabled-state is process-lifetime cached via `sync.OnceValue`; runtime changes to AppArmor state after first check are not observed.
- Strict enabled check expects first byte `'Y'`; relies on kernel file format stability.
- Hardcoded `/sbin` special-case may miss uncommon install paths unless discoverable via `$PATH`.

### Study Notes
- Pattern highlights:
  - Interface-seamed system calls for deterministic tests.
  - Two-layer caching:
    - global singleton verifier object,
    - once-only host capability probe.
- For deeper tracing, inspect call sites invoking `IsSupported()` to see when AppArmor fallback/disable behavior is triggered upstream.

