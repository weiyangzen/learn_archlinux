# Research: sources/virtualization-containers/moby/integration/internal/requirement/requirement_windows.go

Source group: `group-032725-673675fc03cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/internal/requirement/requirement.go`

**Purpose**
- Provides a test helper (`HasHubConnectivity`) to gate integration tests on outbound access to Docker Hub.

**Important symbols / behavior**
- `HasHubConnectivity(t *testing.T) bool`
- Uses `http.Client{Timeout: 15 * time.Second}` and GETs `https://hub.docker.com`.
- Calls `t.Helper()` so failures are attributed to caller test.
- Closes `resp.Body` when non-nil.
- Returns `true` only when `err == nil`.
- Special-cases `errors.Is(err, net.ErrClosed)` with `t.Fatalf("Timeout ...")`.

**Dependencies**
- Stdlib only: `net/http`, `net`, `errors`, `testing`, `time`.

**Integration role**
- Acts as an environment requirement check for integration tests that rely on registry/hub connectivity.

**Risks / caveats**
- External network dependency can make tests flaky in CI/offline/proxy-restricted environments.
- Timeout handling is narrow: timeout errors are usually context/deadline related, not necessarily `net.ErrClosed`.
- Hardcoded external endpoint (`hub.docker.com`) may be blocked/redirected in some regions.

**Study notes**
- Compare with other requirement helpers to see how callers interpret `false` vs fatal behavior.
- Check whether this helper is intended to skip tests or fail hard in connectivity-limited CI.

---

## `sources/virtualization-containers/moby/integration/internal/requirement/requirement_linux.go`

**Purpose**
- Linux-specific requirement checks for cgroup namespace and `overlay2` graphdriver support.

**Important symbols / behavior**
- `CgroupNamespacesEnabled() bool`
  - Checks existence of `/proc/self/ns/cgroup`; returns `false` if missing.
- `overlayFSSupported() bool` (package-private)
  - Runs `/bin/sh -c "cat /proc/filesystems"` via `icmd.RunCommand`.
  - Returns `true` if output contains `"overlay\n"`.
- `Overlay2Supported(kernelVersion string) bool`
  - Requires `overlayFSSupported()`.
  - Parses kernel release via `kernel.ParseRelease`.
  - Compares against minimum `kernel.VersionInfo{Kernel: 4}`.

**Dependencies**
- Stdlib: `os`, `strings`.
- External:
  - `github.com/moby/moby/v2/pkg/parsers/kernel` (kernel version parse/compare).
  - `gotest.tools/v3/icmd` (command execution in tests).

**Integration role**
- Provides runtime host-capability predicates used by integration tests to decide whether overlay2/cgroup-namespace-dependent scenarios can run.

**Risks / caveats**
- Shelling out to read `/proc/filesystems` is heavier/less direct than file read APIs and depends on `/bin/sh`.
- Overlay check is string-based and assumes expected formatting.
- Kernel major-version threshold (`>=4`) is coarse; distro backports could make capability checks imperfect.
- Path existence check for cgroup namespace is binary and does not validate deeper namespace behavior.

**Study notes**
- Trace where `Overlay2Supported` is consumed; caller may pass daemon/kernel versions with different semantics.
- Check if nonstandard environments (containers, minimal distros) affect `/proc/filesystems` visibility.

---

## `sources/virtualization-containers/moby/integration/internal/requirement/requirement_windows.go`

**Purpose**
- Windows build-target stubs for overlay-related requirement checks.

**Important symbols / behavior**
- Build constraint: `//go:build windows`.
- `overlayFSSupported() bool` always `false`.
- `Overlay2Supported(kernelVersion string) bool` always `false`.

**Dependencies**
- No imports; pure stubs.

**Integration role**
- Maintains cross-platform API compatibility for the `requirement` package while explicitly disabling overlay2 support checks on Windows.

**Risks / caveats**
- Hardcoded `false` means any test path relying on overlay2 capability is always gated off on Windows, regardless of future feature changes.
- `kernelVersion` parameter is intentionally unused here.

**Study notes**
- Confirm whether Windows has separate graphdriver capability checks elsewhere (this file intentionally does not provide them).

