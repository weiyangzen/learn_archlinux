# Research: sources/virtualization-containers/buildah/internal/rpc/listen/listen.go

Source group: `group-027274-1d151a6854c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/internal/rpc/listen/listen.go`

**Purpose**
- Provides a helper `Listen(location string)` that creates a Unix-domain RPC listener and returns:
  1. the `net.Listener`,
  2. a unified teardown function (`closeAndCleanup`),
  3. an error.

**Important symbols / configuration**
- `Listen(location string) (net.Listener, func() error, error)`
- `location == ""` behavior:
  - Creates temp parent dir via `os.MkdirTemp(tmpdir.GetTempDir(), "buildah-socket")`.
  - Uses socket path `<tempdir>/build.sock`.
  - Sets `cleanup` to `os.RemoveAll(tempdir)`.
- Non-empty `location` behavior:
  - Uses caller-provided path.
  - `cleanup` is a no-op.
- Listener creation:
  - `net.ListenUnix("unix", &net.UnixAddr{Net: "unix", Name: location})`.
- Cleanup semantics:
  - `closeAndCleanup` calls listener close + cleanup and returns `errors.Join(lerr, cerr)`.
  - Explicitly suppresses `net.ErrClosed` on close.

**Dependencies**
- Stdlib: `errors`, `fmt`, `net`, `os`, `path/filepath`.
- Internal: `go.podman.io/buildah/internal/tmpdir` (temp-dir policy source).

**Integration role**
- Likely a low-level RPC socket bootstrap utility for Buildah internals.
- Encapsulates lifecycle management so higher-level RPC server code can reliably defer one teardown callback.

**Risks / edge cases**
- Caller-provided `location` may fail if path already exists, parent dir missing, or permissions/SELinux constraints block Unix socket creation.
- `cleanup` for explicit `location` does not remove socket file; stale socket handling must be managed elsewhere.
- Temp-dir cleanup uses `RemoveAll`; safe for generated dirs, but assumes no unexpected sharing.

**Study notes**
- Good pattern: initialize no-op cleanup, then override when resources are allocated.
- `errors.Join` preserves both primary and cleanup errors.
- `net.ErrClosed` normalization avoids false-positive failures during normal server shutdown paths.

