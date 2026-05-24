# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/connhelper/npipe/npipe_windows.go

Source group: `group-033549-2a04ca1fb2f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/connhelper/npipe/npipe.go`

- **Purpose**: Registers `npipe` as a BuildKit connection-helper scheme at package init time.
- **Important symbols/config**:
  - `init()`: side-effect registration hook.
  - `connhelper.Register("npipe", Helper)`: binds scheme name to package-level `Helper` function (platform-specific implementation via build tags).
- **Dependencies**:
  - `github.com/moby/buildkit/client/connhelper` for registry API.
- **Integration role**:
  - Enables `npipe://...` endpoint parsing/dispatch through BuildKit’s generic connhelper registry.
- **Risks**:
  - Relies on import side effects; if package is not imported, scheme won’t be registered.
- **Study notes**:
  - Track where connhelper packages are imported for registration, and where `Register` map is consumed during client connection setup.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/connhelper/npipe/npipe_other.go`

- **Purpose**: Non-Windows fallback implementation of `Helper` that explicitly rejects npipe usage.
- **Important symbols/config**:
  - Build tag: `//go:build !windows`.
  - `Helper(u *url.URL)`: always returns `nil` helper and error `"npipe connections are only supported on windows"`.
- **Dependencies**:
  - Standard libs: `errors`, `net/url`.
  - BuildKit type: `connhelper.ConnectionHelper` (return type).
- **Integration role**:
  - Keeps API shape consistent across platforms while enforcing platform constraint at runtime.
- **Risks**:
  - Error is runtime, not compile-time at call site; callers must surface this clearly.
- **Study notes**:
  - Check whether higher-level code prefilters unsupported schemes by OS or just propagates this error.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/connhelper/npipe/npipe_windows.go`

- **Purpose**: Windows implementation of `npipe` connection helper, converting URL-like input into a Windows named-pipe path and returning a context-aware dialer.
- **Important symbols/config**:
  - Build tag: `//go:build windows`.
  - `Helper(u *url.URL)`: parses by splitting `u.String()` on `"://"`; transforms `/` to `\`.
  - Returns `&connhelper.ConnectionHelper{ ContextDialer: ... }`.
  - Dial path via `winio.DialPipeContext(ctx, address)`.
- **Dependencies**:
  - `github.com/Microsoft/go-winio` for named pipe dialing.
  - `github.com/moby/buildkit/client/connhelper` for helper contract.
  - `github.com/pkg/errors` for formatted error.
  - Standard: `context`, `net`, `net/url`, `strings`.
- **Integration role**:
  - Supplies the concrete transport for BuildKit client connections over Windows named pipes under the `npipe` scheme.
- **Risks**:
  - Uses `u.String()` and manual split instead of structured URL fields; unusual/encoded inputs may behave unexpectedly.
  - Blind slash replacement could mis-handle edge formatting cases.
  - Ignores `addr` parameter in `ContextDialer`, always uses precomputed `address` (likely intentional, but worth noting).
- **Study notes**:
  - Compare behavior with other connhelpers (`ssh`, `docker-container`, etc.) for consistency in URL normalization and error handling.
  - Verify expected accepted forms (`npipe://./pipe/...` style) in caller tests or docs.

