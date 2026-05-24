# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/handshaker/service/service.go

Source group: `group-034418-4461e9001b66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/handshaker/service/service.go`

### Purpose
Provides a small connection manager for ALTS handshaker service clients inside VM/hypervisor setups. It memoizes gRPC client connections by handshaker address so callers reuse one long-lived connection per address.

### Important Symbols / Configuration
- `mu sync.Mutex`: global lock guarding connection map access.
- `hsConnMap map[string]*grpc.ClientConn`: singleton cache keyed by handshaker service address.
- `Dial(hsAddress string) (*grpc.ClientConn, error)`:
  - Returns cached connection if present.
  - Otherwise creates and stores a new connection.
  - Uses:
    - `grpc.WithTransportCredentials(insecure.NewCredentials())`
    - `grpc.WithDisableServiceConfig()` (explicitly avoids DNS TXT service-config lookup timeouts).
  - Conditionally adds keepalive when `envconfig.ALTSHandshakerKeepaliveParams` is true:
    - `Timeout: 10s`, `Time: 10m`.
- `CloseForTesting() error`:
  - Closes all cached connections and resets `hsConnMap`.
  - Intended only for tests.

### Dependencies
- `google.golang.org/grpc`
- `google.golang.org/grpc/credentials/insecure`
- `google.golang.org/grpc/internal/envconfig`
- `google.golang.org/grpc/keepalive`
- stdlib: `sync`, `time`

### Integration Role
- Sits in ALTS internal handshaker path as shared connection bootstrap/cache.
- Enables multiple ALTS handshake operations to use a stable channel to the hypervisor-side handshaker service.
- Vendor location indicates this is imported behavior from upstream gRPC, not local project-specific logic.

### Risks / Caveats
- Global mutable state (`hsConnMap`) can leak stale/broken connections for process lifetime unless explicitly reset (only test helper does reset).
- `CloseForTesting()` is not mutex-protected; concurrent calls with `Dial()` could race in unsafe test usage.
- Uses insecure transport credentials by design for local/hypervisor trust boundary; misuse outside intended environment would be risky.
- Single lock around map simplifies correctness but can serialize high-frequency dial calls.

### Study Notes
- `grpc.NewClient(...)` is used instead of classic `grpc.Dial(...)`, useful to track API-version expectations in vendored gRPC.
- `WithDisableServiceConfig()` comment documents a concrete operational issue (systemd-resolved TXT lookup timeouts), signaling reliability hardening rather than feature behavior.
- Keepalive is behind envconfig flag, so runtime behavior depends on process env/internal gRPC config defaults.

