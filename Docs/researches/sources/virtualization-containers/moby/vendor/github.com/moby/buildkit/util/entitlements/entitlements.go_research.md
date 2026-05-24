# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/entitlements/entitlements.go

Source group: `group-033660-1827b5b71125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/entitlements/entitlements.go`

### Purpose
Implements BuildKit entitlement parsing, validation, and whitelisting. It converts user/daemon entitlement strings into a typed set, supports entitlement-specific config (currently `device`), and enforces whether requested runtime values are permitted.

### Important Symbols / Configuration
- `type Entitlement string` + constants:
  - `security.insecure`
  - `network.host`
  - `device`
- `all map[Entitlement]struct{}`: authoritative registry of recognized entitlement keys.
- `EntitlementsConfig` interface:
  - `Merge(EntitlementsConfig) error` for combining repeated entitlement entries.
- `DevicesConfig`:
  - `Devices map[string]string` (alias -> device name, or device -> empty alias marker)
  - `All bool` (empty device config means “all devices”).
- `ParseDevicesConfig(s string)`:
  - Parses CSV-style fields.
  - First field is device name; optional `alias=...`.
- `Parse(s string)`:
  - Splits `key=rest`.
  - Special-cases `device` to parse config.
  - Validates entitlement name against `all`.
- `WhiteList(allowed, supported []Entitlement)`:
  - Parses all `allowed`.
  - Optionally intersects with daemon-supported entitlements.
  - Merges duplicate entries via `Merge`.
- `Set`:
  - `Allowed(e)` membership check.
  - `Check(v Values)` currently enforces only `network.host` and `security.insecure`.
- `Values`:
  - Requested runtime capability flags and device set (`Devices map[string]struct{}`).

### Dependencies
- Standard library: `strings` (`Cut`).
- External:
  - `github.com/pkg/errors` for formatted errors.
  - `github.com/tonistiigi/go-csvvalue` for robust CSV field parsing in device configs.

### Integration Role
Acts as a central entitlement gate between:
1. configuration inputs (CLI/build request/daemon allowlist), and  
2. execution-time capability checks (`Set.Check` against `Values`).

It also normalizes repeated entitlement declarations (especially `device`) into a merged internal representation.

### Risks / Gaps
- `Set.Check` does not validate `Values.Devices`; device entitlement presence/config must be enforced elsewhere or device rules could be under-checked.
- `ParseDevicesConfig` assumes `fields[0]` exists when `s != ""`; safety depends on `csvvalue.Fields` never returning empty for non-empty input.
- Recursive call in `WhiteList` (for `supported`) is simple but slightly indirect.
- Alias collision behavior is overwrite-on-merge (`map` assignment), no conflict warning.

### Study Notes
- Key pattern: entitlement-specific config is extensible via `EntitlementsConfig` + parse switch in `Parse`.
- To add a new entitlement with config:
  1. add constant and `all` entry,
  2. add config struct implementing `Merge`,
  3. extend `Parse`,
  4. add enforcement in `Set.Check` (or caller path) as needed.
- Behavior distinction is important:
  - unknown entitlement rejected early,
  - known entitlement may carry optional parsed config (`device` only today).

