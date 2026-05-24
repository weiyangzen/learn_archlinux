# Research: sources/virtualization-containers/moby/daemon/libnetwork/nlwrap/nlwrap_linux.go

Source group: `group-032588-aba0fcd79192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/nlwrap/nlwrap_linux.go`

### Purpose
`nlwrap` is a Linux-only safety wrapper around `vishvananda/netlink` APIs that may return `netlink.ErrDumpInterrupted` (`NLM_F_DUMP_INTR`), adding:
- bounded retries (`maxAttempts = 5`)
- fallback behavior that can discard `ErrDumpInterrupted` and return partial data
- safer namespace/thread handling for netns-bound handle/subscription creation (to avoid “tainted” Go runtime threads)

### Important Symbols / Configuration
- `const maxAttempts = 5`: retry ceiling for interrupted dump-style netlink calls.
- `type Handle struct { *netlink.Handle }`: thin wrapper so call sites can use wrapped methods.
- `NewHandle(...)`: passthrough handle creation.
- `NewHandleAt(ns, ...)`: key fix vs upstream behavior; does explicit `LockOSThread`, `setns`, handle creation, and restore attempt.
- `retryOnIntr(f func() error)`: retries only when error matches `netlink.ErrDumpInterrupted`.
- `discardErrDumpInterrupted(err error)`: converts `ErrDumpInterrupted` to `nil` and logs warning + stack.
- Wrapped APIs include `AddrList`, `LinkByName`, `LinkList`, `RouteList`, `Xfrm*List`, conntrack list/delete, and `LinkSubscribeWithOptions`.

### Dependencies
- `github.com/vishvananda/netlink`: underlying netlink operations and error sentinel.
- `github.com/vishvananda/netns`: namespace get/set.
- `runtime`: `LockOSThread`/`UnlockOSThread` to control thread lifecycle around namespace switching.
- `github.com/pkg/errors`: `errors.Is`, stack-wrapped logging.
- `github.com/containerd/log`: operational visibility for retries/discarded errors.

### Integration Role
This file is a reliability boundary in Docker/libnetwork’s Linux network control path:
- shields higher layers from transient dump interruptions
- preserves legacy behavior (return data even when dump interrupted)
- prevents namespace contamination when creating handles/subscriptions in non-default netns, especially relevant in rootless/permission-constrained environments

### Risks / Edge Cases
- Data consistency tradeoff: after retries exhausted, code may return incomplete/inconsistent snapshots while suppressing error.
- Observability vs correctness: warning logs help detection, but callers may proceed as if successful.
- Thread lifecycle complexity: deliberate “keep locked until goroutine exits” path when netns restore fails is subtle and easy to regress.
- Potential compatibility concern: `for range maxAttempts` relies on modern Go integer-range semantics; older toolchains would fail.
- `LinkSubscribeWithOptions` netns path returns `<-errCh`; behavior depends on subscribe call returning, which may be long-lived by design.

### Study Notes
- Compare this wrapper’s behavior to raw `netlink` v1.2.1+ semantics to understand why legacy-compatible error discarding was chosen.
- Trace all call sites using `nlwrap.Handle` vs raw `netlink` to confirm consistent safety coverage.
- Validate operational expectations: logs for repeated interruptions should be monitored since they indicate churn/races in kernel networking state.
- For rootless scenarios, this file is critical to avoid cross-goroutine netns bleed caused by failed `setns` restoration.

