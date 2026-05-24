# Research: sources/virtualization-containers/containerd/internal/cri/bandwidth/fake_shaper.go

Source group: `group-028457-0811a73276c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/bandwidth/doc.go`
- **Purpose:** Package doc stub; declares `bandwidth` package as utilities for bandwidth shaping.
- **Important symbols/configuration:** No runtime symbols; only package-level documentation.
- **Dependencies:** None beyond Go package declaration.
- **Integration role:** Entry documentation point for the internal CRI bandwidth module.
- **Risks:** No functional risk; comment is minimal and does not describe behavior/contracts.
- **Study notes:** Real behavior lives in `interfaces.go`, `linux.go`, `unsupported.go`, and `utils.go`.

### `sources/virtualization-containers/containerd/internal/cri/bandwidth/fake_shaper.go`
- **Purpose:** Test/dummy `Shaper` implementation with minimal behavior.
- **Important symbols/configuration:** `FakeShaper{CIDRs, ResetCIDRs}`; `Reset` appends CIDR; `GetCIDRs` returns preset list; other methods return `errdefs.ErrNotImplemented`.
- **Dependencies:** `github.com/containerd/errdefs`, `k8s.io/apimachinery/pkg/api/resource`.
- **Integration role:** Useful as a stub in tests or non-functional wiring paths where only reset/list behavior is needed.
- **Risks:** Easy to misuse in production paths because `Limit/Reconcile*` are unimplemented; comment warns but no compile-time guard.
- **Study notes:** `ResetCIDRs` acts as call-trace state for assertions.

### `sources/virtualization-containers/containerd/internal/cri/bandwidth/interfaces.go`
- **Purpose:** Defines the package contract for traffic shaping backends.
- **Important symbols/configuration:** `type Shaper interface` with `Limit`, `Reset`, `ReconcileInterface`, `ReconcileCIDR`, `GetCIDRs`; comments define units as bits/sec and CIDR semantics (aggregate, overlapping CIDRs counted against all matches).
- **Dependencies:** `k8s.io/apimachinery/pkg/api/resource` for bandwidth quantities.
- **Integration role:** Core abstraction allowing Linux `tc` backend, unsupported backend, and fakes to be swapped by build/runtime context.
- **Risks:** Contract relies heavily on comments; parameter naming across implementations can cause ingress/egress confusion if callers assume wrong direction.
- **Study notes:** Reconcile methods imply idempotent/repair behavior beyond simple set/delete operations.

### `sources/virtualization-containers/containerd/internal/cri/bandwidth/linux.go`
- **Purpose:** Linux-only `tc`-based `Shaper` implementation (`//go:build linux`).
- **Important symbols/configuration:**  
  - `tcShaper{e executil.Interface, iface string}` with constructor `NewTCShaper(iface)`.  
  - Regexes: `classShowMatcher`, `classAndHandleMatcher` parse `tc` output.  
  - Core methods: `Limit`, `Reset`, `ReconcileInterface`, `ReconcileCIDR`, `GetCIDRs`.  
  - Helpers: `nextClassID`, `hexCIDR`/`asciiCIDR`, `findCIDRClass`, `interfaceExists`, `initializeInterface`, `deleteInterface`, `makeKBitString`.
- **Dependencies:** stdlib (`bufio`, `bytes`, `encoding/hex`, `net`, etc.), `k8s.io/utils/exec` for command execution, `k8s.io/apimachinery/pkg/api/resource`, `k8s.io/apimachinery/pkg/util/sets`, `containerd/log`, `containerd/internal/lazyregexp`.
- **Integration role:** Implements actual pod/network shaping via `tc qdisc/class/filter` commands on a target interface.
- **Risks:**  
  - Fragile parsing of `tc` textual output (format/version differences can break regex/field assumptions).  
  - Partial failure handling: `Limit` can create one class/filter then fail later, leaving drift.  
  - `ReconcileCIDR` only ensures existence, not bandwidth correctness (`TODO`).  
  - `ReconcileInterface` indexes `fields[2]` after a short-length check pattern that assumes specific output shape.
- **Study notes:** CIDR matching is converted to hex when inspecting existing filters; creation uses plain `match ip src/dst <cidr>`. Class IDs are bounded to `<10000`.

### `sources/virtualization-containers/containerd/internal/cri/bandwidth/unsupported.go`
- **Purpose:** Non-Linux fallback implementation (`//go:build !linux`).
- **Important symbols/configuration:** `unsupportedShaper`; `NewTCShaper` returns it; `Limit/Reconcile*` return `ErrNotImplemented`; `Reset` no-op success; `GetCIDRs` returns empty slice.
- **Dependencies:** `github.com/containerd/errdefs`, `k8s.io/apimachinery/pkg/api/resource`.
- **Integration role:** Keeps API available cross-platform without Linux `tc` behavior.
- **Risks:** Silent `Reset` success may hide unsupported behavior in callers expecting enforcement; inconsistent behavior versus other unimplemented methods.
- **Study notes:** Build tags ensure same constructor name compiles on all platforms.

### `sources/virtualization-containers/containerd/internal/cri/bandwidth/utils.go`
- **Purpose:** Parse/validate pod annotation bandwidth values.
- **Important symbols/configuration:**  
  - Bounds: `minRsrc = 1k`, `maxRsrc = 1P`.  
  - `validateBandwidthIsReasonable(*resource.Quantity)` enforces min/max.  
  - `ExtractPodBandwidthResources(map[string]string)` reads `kubernetes.io/ingress-bandwidth` and `kubernetes.io/egress-bandwidth`.
- **Dependencies:** `fmt`, `k8s.io/apimachinery/pkg/api/resource`.
- **Integration role:** Converts annotation strings into typed quantities for later shaping calls.
- **Risks:** Validation message says `kbit`/`Pbit`, but bounds are based on generic `Quantity` values; interpretation depends on provided unit correctness.
- **Study notes:** Nil annotations safely return `(nil, nil, nil)`; each annotation is optional and validated independently.

