# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/port.go

Source group: `group-035457-571bb17de46d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/port.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/port.go)

**Purpose**
Defines the core `port` package contracts for RootlessKit port forwarding: request/status data models plus parent/child driver interfaces and lifecycle hooks.

**Important symbols / configuration**
- `Spec`: forwarding request schema.
- `Proto`: allowed values are `tcp`, `tcp4`, `tcp6`, `udp`, `udp4`, `udp6`; note `tcp` may bind dual-stack via Go `net.Listen` behavior.
- `ParentIP`/`ParentPort`: host-side bind target.
- `ChildIP`/`ChildPort`: child-side destination; defaults are driver-dependent (documented as `127.0.0.1` for builtin, slirp child IP for slirp driver).
- `Status`: runtime mapping with integer `ID` and `Spec`.
- `Manager` interface: `AddPort`, `ListPorts`, `RemovePort`; explicitly required to be thread-safe.
- `ParentDriver`: extends `Manager`, adds driver info API, opaque child bootstrap data, and parent lifecycle runner.
- `ChildDriver`: child-namespace runner using opaque parent-provided data.
- `ChildContext`: optional TAP IP context for parent driver startup.

**Dependencies**
- Standard library: `context`, `net`.
- Internal dependency: `github.com/rootless-containers/rootlesskit/v2/pkg/api` (`PortDriverInfo`).

**Integration role**
This file is the abstraction seam between:
- API/control-plane logic (`Manager` methods),
- parent process driver runtime (`RunParentDriver` with init/quit channels),
- child namespace setup (`RunChildDriver` with opaque data + detached netns path).
It enables multiple driver implementations behind a common contract.

**Risks / caveats**
- Concurrency risk if `Manager` implementations violate thread-safety.
- Network behavior ambiguity with `tcp` dual-stack and wildcard/empty `ParentIP`.
- Driver-specific `ChildIP` defaults can cause inconsistent behavior across backends.
- `OpaqueForChild` uses untyped `map[string]string`, so key contract mismatches are easy.
- Lifecycle ordering relies on channel discipline (`initComplete`, `quit`) and blocking semantics.

**Study notes**
- Next step is to inspect concrete `ParentDriver`/`ChildDriver` implementations to map actual opaque keys, startup ordering, and error/cleanup behavior.
- Verify where `Spec` validation occurs (proto/value ranges, IP/port sanity), since this file only defines types/contracts.

