# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/rlkclient/rootlesskit_client_linux.go

Source group: `group-032572-a5a4d273378d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [rootlesskit_client_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/daemon/libnetwork/internal/rlkclient/rootlesskit_client_linux.go)

**Purpose**
- Bridges Moby/libnetwork port publishing with RootlessKit’s PortManager in rootless mode.
- Replaces old `rootlesskit-docker-proxy` behavior by registering/unregistering host↔child port mappings via RootlessKit API.

**Important symbols and configuration**
- `PortDriverClient`: holds RootlessKit API client, active port driver name, supported protocol set, optional forced child IP.
- `NewPortDriverClient(ctx)`:
- Reads `ROOTLESSKIT_STATE_DIR` and connects to `${STATE_DIR}/api.sock`.
- Calls `Info`; errors if API unavailable/too old (expects RootlessKit with Info API support; comment references v0.14.0+).
- Returns `nil, nil` when port driver is `none`/`implicit` (integration disabled).
- Handles `DisallowLoopbackChildIP` by requiring `NetworkDriver.ChildIP` (notably for `slirp4netns` port driver).
- `proto(proto, hostIP)`: normalizes `tcp`/`udp` to `tcp4`/`tcp6`-style suffix expected by RootlessKit/libnetwork interop.
- `ChildHostIP(...)`: maps host IP to child-namespace target IP; returns invalid `netip.Addr{}` if protocol family unsupported.
- `ProtocolUnsupportedError`: typed error for unsupported API protocol by current RootlessKit port driver.
- `AddPort(...)`: adds mapping and returns cleanup closure that removes mapping via `RemovePort(context.WithoutCancel(ctx), id)`.

**Dependencies**
- External: `github.com/rootless-containers/rootlesskit/v3/pkg/api/client`, `.../pkg/port`.
- Stdlib: `context`, `net/netip`, `os`, `filepath`, `strings`, `errors`, `fmt`.

**Integration role**
- Sits in libnetwork internal rootless integration path: when Docker publishes/unpublishes ports, this client informs RootlessKit port driver so host-reachable forwarding is established correctly.
- Supports IP-family-aware protocol handling needed by newer libnetwork behavior.
- Provides child-namespace host-IP substitution logic used by mapping/rule generation in rootless networking flow.

**Risks / edge cases**
- Silent disable path (`NewPortDriverClient` returns `nil,nil`) can mask missing integration if callers don’t log mode decisions.
- Unsupported proto-family (e.g., `tcp6` with `slirp4netns` port driver) yields invalid addr in `ChildHostIP` or `ProtocolUnsupportedError` in `AddPort`; caller handling is critical.
- Requires `ROOTLESSKIT_STATE_DIR`; misconfiguration hard-fails setup.
- If returned cleanup function is not invoked, RootlessKit port mappings may leak.
- `DisallowLoopbackChildIP` path hard-fails if network driver lacks child IP, making driver combinations brittle.

**Study notes**
- Verify caller behavior for:
- handling `nil` client from `NewPortDriverClient`,
- handling invalid `netip.Addr` from `ChildHostIP`,
- handling `*ProtocolUnsupportedError` from `AddPort`.
- Trace where cleanup closure from `AddPort` is stored/executed to confirm unpublish lifecycle correctness.
- Compare behavior across RootlessKit drivers (`builtin` vs `slirp4netns`) for IPv6 publish support.

