# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/driver/driver.go

Source group: `group-037556-3ca97dfaa959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/internal/driver/driver.go`

**Purpose**
- Provides parsing/validation for storage driver option strings in the form `"[driver].optname=val"`.
- Normalizes option keys and enforces a whitelist of recognized driver names before downstream driver-specific parsing.

**Important symbols / configuration**
- `isKnownDriverName(driver string) bool`
  - Hardcoded known drivers: `overlay`, `overlay2`, `btrfs`, `zfs`, `vfs`.
  - Explicitly includes `overlay2` as a special accepted alias for option parsing.
- `ParseDriverOption(option string) (driver, optName, val string, err error)`
  - Uses key/value parse first.
  - Lowercases the key (`strings.ToLower`), so driver and option names become case-insensitive.
  - Splits on first `.` via `strings.Cut`:
    - With prefix: `driver.opt` => driver-scoped option.
    - Without prefix: `opt` => global option (`driver == ""`, meant for all drivers).
  - Rejects unknown non-empty driver prefixes with formatted error.

**Dependencies**
- Standard library:
  - `fmt` for error formatting.
  - `strings` for lowercase and split.
- Internal package:
  - `go.podman.io/storage/pkg/parsers` (`ParseKeyValueOpt`) for base `key=value` parsing.

**Integration role**
- Sits at the input boundary for storage-driver options, producing a normalized tuple consumed by storage driver configuration logic.
- Decouples syntactic parsing (`key=value`) from semantic validation (known driver prefixes).

**Risks / edge cases**
- Known-driver list is static; adding new drivers requires code update here or options will fail validation.
- Case normalization may hide user typos in case-sensitive downstream expectations (if any), though current intent is case-insensitive matching.
- `strings.Cut` uses first dot only; option names can still contain additional dots (`driver.a.b`) and are treated as part of `optName`.
- Empty driver prefix (`.opt=val`) is not explicitly rejected in this function beyond resulting split behavior from parser output.

**Study notes**
- Comment clarifies why a compile-time `drivers` map is not used: parser should recognize all known names, not only compiled-in ones.
- Important behavioral contract: empty driver in return value means “apply to all drivers.”

