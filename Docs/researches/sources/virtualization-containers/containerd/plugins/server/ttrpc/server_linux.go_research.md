# Research: sources/virtualization-containers/containerd/plugins/server/ttrpc/server_linux.go

Source group: `group-028584-70a6c166e49f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/server/ttrpc/plugin.go`

- **Purpose**: Registers the `ttrpc` server as a `ServerPlugin`, wires config defaults, discovers service providers from other plugins, and starts a listener-backed ttrpc server.
- **Important symbols/config**:
  - `type config { Address, UID, GID }` with TOML tags.
  - `defaultAddress := defaults.DefaultAddress + ".ttrpc"` preserves legacy endpoint naming.
  - `Requires: [plugins.TTRPCPlugin, plugins.GRPCPlugin]` ensures dependent plugin categories are loaded.
  - `InitFn`: creates server via `newTTRPCServer()`, scans all plugins, calls `RegisterTTRPC(*ttrpc.Server)` when available, skips startup if no services.
  - `server.Start(ctx)`: binds endpoint with `sys.GetLocalListener(address, uid, gid)` and serves via `internal.Serve`.
- **Dependencies**:
  - Containerd plugin system: `plugin`, `registry`, `plugins`, `plugin.InitContext`.
  - Runtime/platform helpers: `defaults`, `pkg/sys`, `plugins/server/internal`.
  - RPC server: `github.com/containerd/ttrpc`.
- **Integration role**:
  - Acts as the orchestration layer between plugin discovery and transport serving.
  - Tolerates partial plugin init failures by iterating `GetAll()` and ignoring failing instances, so unrelated failed plugins do not block ttrpc.
  - Bridges both `TTRPCPlugin` and `GRPCPlugin` instances that expose `RegisterTTRPC`.
- **Risks**:
  - If no plugin successfully registers ttrpc services, plugin is skipped (`no ttrpc services configured`).
  - Listener setup fails on bad path/permissions/ownership mismatch.
  - Registration failure from any service aborts init.
  - `context.WithoutCancel(ctx)` in serve path means request handling may outlive parent cancellation semantics.
- **Study notes**:
  - Key design choice: resilient service discovery despite independent plugin failures (not using type-filter helper that short-circuits).
  - Security/ownership is delegated to listener creation and OS-specific server setup.

## `sources/virtualization-containers/containerd/plugins/server/ttrpc/server_linux.go`

- **Purpose**: Linux-specific ttrpc server constructor with stricter local-socket authentication and OpenTelemetry interceptor.
- **Important symbols/config**:
  - `newTTRPCServer()` returns `ttrpc.NewServer(...)`.
  - `ttrpc.WithServerHandshaker(ttrpc.UnixSocketRequireSameUser())` enforces same-user peer requirement on Unix socket handshake.
  - `ttrpc.WithUnaryServerInterceptor(otelttrpc.UnaryServerInterceptor())` enables tracing instrumentation.
- **Dependencies**:
  - `github.com/containerd/ttrpc`
  - `github.com/containerd/otelttrpc`
- **Integration role**:
  - Provides the `newTTRPCServer` implementation selected at build time for Linux; called by `plugin.go` init path.
- **Risks**:
  - Same-user handshake can block legitimate cross-UID access patterns if expected by environment.
  - Telemetry interceptor introduces extra middleware path (overhead/misconfiguration surface).
- **Study notes**:
  - Linux gets the strongest local auth behavior among provided variants.

## `sources/virtualization-containers/containerd/plugins/server/ttrpc/server_otel.go`

- **Purpose**: Windows/Solaris constructor variant enabling OpenTelemetry interceptor without Linux Unix-socket same-user handshake.
- **Important symbols/config**:
  - Build tag: `//go:build windows || solaris`.
  - `newTTRPCServer()` uses `ttrpc.WithUnaryServerInterceptor(otelttrpc.UnaryServerInterceptor())`.
- **Dependencies**:
  - `ttrpc`, `otelttrpc`.
- **Integration role**:
  - Build-target-specific implementation used by `plugin.go` on Windows/Solaris.
- **Risks**:
  - Lacks Linux-specific handshake control; security posture relies on platform listener behavior and access controls outside this function.
- **Study notes**:
  - Keeps observability parity with Linux while adapting to platform capability differences.

## `sources/virtualization-containers/containerd/plugins/server/ttrpc/server_other.go`

- **Purpose**: Fallback constructor for non-Linux, non-Windows, non-Solaris targets.
- **Important symbols/config**:
  - Build tag: `//go:build !linux && !windows && !solaris`.
  - `newTTRPCServer()` returns bare `ttrpc.NewServer()` (no interceptor/handshaker options).
- **Dependencies**:
  - `github.com/containerd/ttrpc` only.
- **Integration role**:
  - Ensures package compiles and server can still initialize on other OSes.
- **Risks**:
  - No otel interceptor (reduced observability).
  - No explicit handshake customization (potentially weaker or default-only peer controls).
- **Study notes**:
  - This is a minimal compatibility path; feature/security parity depends on upstream defaults.

