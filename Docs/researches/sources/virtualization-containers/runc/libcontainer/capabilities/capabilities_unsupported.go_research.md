# Research: sources/virtualization-containers/runc/libcontainer/capabilities/capabilities_unsupported.go

Source group: `group-037033-d102fb0e59b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/libcontainer/capabilities/capabilities.go`

**Purpose**
Linux-only capability management helper for `runc` that translates OCI-style capability name lists into kernel/moby capability operations and applies them to the current process/container setup path.

**Important symbols / configuration**
- `capToStr(c capability.Cap) string`: normalizes enum values to `CAP_*` strings.
- `capMap = sync.OnceValues(...)`: lazily builds a map of *supported-on-this-host* capabilities (`ListSupported`), cached once.
- `KnownCapabilities() []string`: returns all *known* capability names (`ListKnown`), used by `runc features`.
- `New(capConfig *configs.Capabilities) (*Caps, error)`:
  - builds per-set capability slices for `BOUNDING`, `EFFECTIVE`, `INHERITABLE`, `PERMITTED`, `AMBIENT`.
  - unknown/unavailable names are ignored and logged once as a warning.
  - initializes `pid` capability handle via `capability.NewPid2(0)` for current process.
- `capSlice(...)`: converts string names to numeric caps, collecting unknowns.
- `type Caps`: holds `pid capability.Capabilities` and resolved set map.
- `ApplyBoundingSet()`: applies only bounding set.
- `ApplyCaps()`: clears/applies caps+bounds, then handles ambient caps separately with compatibility behavior.

**Dependencies**
- External:
  - `github.com/moby/sys/capability` (core cap operations and ambient APIs).
  - `github.com/opencontainers/runc/libcontainer/configs` (input config schema).
  - `github.com/sirupsen/logrus` (warnings).
- Stdlib: `errors`, `fmt`, `maps`, `slices`, `strings`, `sync`, `syscall`.

**Integration role**
Bridges declarative container capability config to effective kernel state at runtime. It is part of the privilege-dropping and security posture enforcement path in container initialization.

**Risks / edge cases**
- Unknown/unavailable capabilities are silently dropped except warning; misconfig can go unnoticed in noisy logs.
- `capSlice` ignores error from `capMap()` internally (`cm, _ := capMap()`), relying on prior `New` call success; safe in current flow but fragile if reused differently.
- Ambient caps errors are intentionally non-fatal per-capability (warn only) for backward compatibility, possibly yielding partial ambient setup.
- Kernel without ambient capability support (`EINVAL`) is tolerated, so behavior differs by host kernel.

**Study notes**
- Distinguish `ListKnown` vs `ListSupported`: CLI/features exposure vs runtime enforcement compatibility.
- Ambient handling is intentionally split from bulk `Apply` due to historical library behavior; this is a compatibility contract, not just implementation detail.

---

## FILE: `sources/virtualization-containers/runc/libcontainer/capabilities/capabilities_linux_test.go`

**Purpose**
Unit test for `New(...)` focusing on filtering/logging behavior for unknown capability names and correct per-capability-set population.

**Important symbols / configuration**
- `capTypes`: expected cap sets under test (`BOUNDING`, `PERMITTED`, `INHERITABLE`, `EFFECTIVE`, `AMBIENT`).
- `TestNew`:
  - input includes one valid (`CAP_CHOWN`) and two invalid names.
  - uses `logrus/hooks/test` global hook to capture warning output.
  - asserts exactly one warning with deterministic sorted unknown list.
  - verifies each capability set contains only `CAP_CHOWN`.

**Dependencies**
- `testing`, `io`, `os`.
- `github.com/moby/sys/capability`, `configs`, `logrus`, `logrus/hooks/test`.

**Integration role**
Protects constructor semantics relied on by higher-level container setup: bad names must not fail init, but must be surfaced and excluded consistently.

**Risks / edge cases**
- Relies on global logger state (`test.NewGlobal`, `logrus.SetOutput`), which can be brittle under parallel tests.
- Assumes `CAP_CHOWN` is available in test environment; likely true on Linux but still host-dependent in principle.

**Study notes**
- Expected warning string encodes sorted unknown list; sorting behavior comes from `slices.Sorted(maps.Keys(...))` in production code.
- Test does not cover apply-time methods (`ApplyCaps`, `ApplyBoundingSet`) or kernel ambient behavior.

---

## FILE: `sources/virtualization-containers/runc/libcontainer/capabilities/capabilities_unsupported.go`

**Purpose**
Non-Linux build stub to keep package resolvable when Linux-specific implementation is excluded.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- Contains only `package capabilities`; no API surface here.

**Dependencies**
- None beyond Go build constraints.

**Integration role**
Ensures platform-specific compilation gating: real capability logic only exists on Linux.

**Risks / edge cases**
- If cross-platform callers expect symbols unconditionally, non-Linux builds would fail unless guarded elsewhere in repository.
- This file alone indicates unsupported platform behavior is enforced at compile-time, not runtime.

**Study notes**
- Useful signal when mapping portability: this package is intentionally Linux-bound and likely referenced behind broader OS-gated code paths.

