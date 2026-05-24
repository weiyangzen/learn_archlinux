# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/internal/supported/supported.go

Source group: `group-027907-0d178548f888`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/internal/supported/supported.go`

**Purpose**
- Provides a singleton `ApparmorVerifier` that checks whether AppArmor support is usable on the host.
- Encapsulates capability checks and `apparmor_parser` binary discovery with memoization.

**Important symbols / configuration**
- `ApparmorVerifier`
  - Fields:
    - `impl verifierImpl`: injected behavior for system calls/runtime checks (testability seam).
    - `parserBinaryPath string`: cached discovered parser path.
- `NewAppArmorVerifier()`
  - Uses `sync.Once` + global `singleton` to return one verifier instance process-wide.
- `IsSupported() error`
  - Fails when:
    - rootless mode (`unshare.IsRootless()`),
    - AppArmor disabled (`runc/libcontainer/apparmor.IsEnabled()` false),
    - `apparmor_parser` not found.
- `FindAppArmorParserBinary() (string, error)`
  - Search order:
    1. cached `parserBinaryPath`
    2. explicit `/sbin/apparmor_parser`
    3. `exec.LookPath("apparmor_parser")`
  - Caches successful path.
- `verifierImpl` interface + `defaultVerifier`
  - Abstracts `os.Stat`, `exec.LookPath`, rootless/AppArmor checks.
  - `//counterfeiter:generate` indicates fake generation for unit tests.

**Dependencies**
- External:
  - `go.podman.io/storage/pkg/unshare` (rootless detection)
  - `github.com/opencontainers/runc/libcontainer/apparmor` (kernel/AppArmor enablement)
  - `github.com/sirupsen/logrus` (debug logs)
- Stdlib:
  - `errors`, `fmt`, `os`, `os/exec`, `path/filepath`, `sync`

**Integration role**
- Acts as the preflight gate for AppArmor-related flows in vendored Podman common code.
- Centralizes environmental validation before attempting profile load/parse operations elsewhere.

**Risks / caveats**
- Singleton state caches parser path globally; stale if environment/path changes during process lifetime.
- `parserBinaryPath` write/read is unsynchronized; benign in many cases but technically concurrent access risk if called from multiple goroutines early.
- Hardcoded `/sbin` first may not cover distro-specific locations except via `$PATH` fallback.
- User-facing error text has typo (`AppAmor`) in one branch.
- Rootless mode is treated as unsupported unconditionally; future kernel/runtime changes could make this assumption outdated.

**Study notes**
- Test strategy likely relies on generated `verifierImpl` fake to simulate all failure branches deterministically.
- If extending behavior, preserve the search-order semantics and singleton contract to avoid behavior drift in callers.

