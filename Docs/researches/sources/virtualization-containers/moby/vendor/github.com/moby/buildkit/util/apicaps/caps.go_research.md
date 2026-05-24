# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/apicaps/caps.go

Source group: `group-033642-4e27854410aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/apicaps/caps.go`

### Purpose
Implements BuildKit API capability modeling and negotiation:
- Defines capability metadata (`Cap`, `CapStatus`, `CapID`).
- Exposes local capability inventory (`CapList`).
- Builds remote capability view (`CapSet`) and checks support (`Supports`, `Contains`).
- Produces user-facing errors for unsupported/disabled features (`CapError`).

### Important Symbols / Configuration
- `ExportedProduct string`: global product name used in upgrade hints; intended to be overridden by vendoring product.
- `CapStatus`:
  - `CapStatusStable`
  - `CapStatusExperimental`
  - `CapStatusPrerelease`
- `Cap` fields include rollout/UX metadata:
  - `Enabled`, `Deprecated`
  - `SupportedHint map[string]string` (per-product version hint)
  - `DisabledReason*` fields
- `CapList.Init(cc ...Cap)`: registers known capabilities (not concurrency-safe with other methods).
- `CapList.All() []*pb.APICap`: serializes known caps to protobuf and sorts by `ID` for deterministic output.
- `CapList.CapSet(caps []*pb.APICap)`: creates lookup set from remote protobuf list.
- `CapSet.Supports(id CapID) error`: strict check (known + present remotely + enabled).
- `CapSet.Contains(id CapID) bool`: only checks remote presence; does not require local definition.
- `CapError.Error()`: builds actionable error text, including experimental/prerelease labeling and optional “added in <version>” hint.

### Dependencies
- Stdlib:
  - `cmp`, `slices` (Go 1.21+ helpers for sorting)
  - `fmt`, `strings`
- Internal protobuf:
  - `github.com/moby/buildkit/util/apicaps/pb` (`pb.APICap`)
- External:
  - `github.com/pkg/errors` for `WithStack` stack-bearing errors

### Integration Role
Sits in the API handshake path between BuildKit client/server components:
- Local side defines known capabilities and defaults via `CapList`.
- Remote side advertises `[]*pb.APICap`.
- `CapSet` is the runtime gate before using optional features.
- Error text guides operators toward upgrades or understanding server-side disables.

### Risks / Edge Cases
- `ExportedProduct` default empty string can produce awkward message text (`please update `) and weak hints unless set by embedding product.
- `Init` overwrites duplicate IDs silently (last write wins).
- `CapList` map is not protected; concurrent writes/reads can race if caller misuses lifecycle.
- `Supports` sets `err.Definition = &c` where `c` is a copied map value; safe but pointer is to copy, not original map entry (important if expecting shared mutability).
- `Contains` may return true for unknown local cap IDs, unlike `Supports`; callers must pick the right semantic.

### Study Notes
- The design cleanly separates:
  - capability definition registry (`CapList`)
  - negotiated runtime state (`CapSet`)
  - diagnostic rendering (`CapError`)
- Deterministic sort in `All()` is useful for stable wire output/tests.
- Disabled vs unsupported is explicitly modeled and surfaced with different operator guidance.

