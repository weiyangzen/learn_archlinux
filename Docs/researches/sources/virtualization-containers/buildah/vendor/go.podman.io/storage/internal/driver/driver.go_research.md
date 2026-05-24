# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/driver/driver.go

Source group: `group-028019-49ea8f8e2b7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/internal/driver/driver.go`

**Purpose**
- Provides lightweight parsing/validation for storage-driver-specific options formatted as `"[driver].optname=val"` (or global `optname=val` with no driver prefix).
- Centralizes known driver-name checks before option dispatch.

**Important symbols / configuration**
- `isKnownDriverName(driver string) bool`
- Hardcoded accepted driver identifiers: `overlay`, `overlay2`, `btrfs`, `zfs`, `vfs`.
- `ParseDriverOption(option string) (driver, optName, val string, err error)`
- Lowercases option key before parsing, so driver/option-key matching is case-insensitive.
- Uses `"overlay2"` compatibility special case even if actual internal driver map differs.

**Dependencies**
- Standard library: `fmt`, `strings`.
- Internal parser: `go.podman.io/storage/pkg/parsers.ParseKeyValueOpt` for initial `key=value` split and validation.

**Integration role**
- Sits at the boundary between raw CLI/config option strings and per-driver option handlers.
- Returns empty `driver` when no prefix exists, signaling caller logic to apply/broadcast option parsing across all drivers.
- Rejects unknown driver prefixes early with explicit error text.

**Risks / edge cases**
- Known-driver list is static; adding a new driver elsewhere without updating this list will cause false “unknown driver” errors.
- Only key is lowercased; value remains untouched (correct for most values, but worth noting for case-sensitive semantics).
- Options with malformed `key=value` are entirely delegated to `ParseKeyValueOpt` behavior.
- `"overlay2"` acceptance may mask naming inconsistencies if downstream logic expects canonical `"overlay"` only.

**Study notes**
- This file is intentionally minimal and policy-focused: parse shape + driver allowlist.
- Key behavioral contract: `(driver="", optName=...)` means global option, not error.
- If researching option flow, next step is to trace callers of `ParseDriverOption` to see how driver-specific vs global options are applied.

