# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/config/config.go

Source group: `group-037568-c8803ccb6894`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/config/config.go`

**Purpose**
- Defines storage-driver-related config structs (TOML-backed) and a helper `GetGraphDriverOptions` that converts selected nested driver settings into `[]string` key-value options like `overlay.size=...`.

**Important symbols / configuration**
- Driver option structs:
  - `BtrfsOptionsConfig`: `min_space`, `size`
  - `OverlayOptionsConfig`: `ignore_chown_errors`, `mountopt`, `mount_program`, `size`, `inodes`, `skip_mount_home`, `use_composefs`, `force_mask`, `sync`
  - `VfsOptionsConfig`: `ignore_chown_errors`, `sync`
  - `ZfsOptionsConfig`: `mountopt`, `fsname`, `size`
- Aggregate struct:
  - `OptionsConfig` models `storage.options` table.
  - Contains global-ish fields (`imagestore`, `pull_options`, `disable-volatile`, userns sizing, `force_mask` as `os.FileMode`) plus nested per-driver blocks (`btrfs`, `overlay`, `vfs`, `zfs`).
- Conversion function:
  - `GetGraphDriverOptions(options OptionsConfig) []string`
  - Emits only nested driver keys; skips empty values.

**Dependencies**
- Standard library:
  - `fmt` for `Sprintf` key formatting.
  - `os` for `os.FileMode` type.
- Internal:
  - `go.podman.io/storage/pkg/configfile` for `configfile.Slice` (TOML list handling).

**Integration role**
- Acts as a boundary between parsed TOML config and lower-level storage driver option passing.
- Centralizes key naming convention (`driver.key=value`) for graph driver consumption.

**Risks / edge cases**
- Many logically boolean/typed values are stored as `string` in nested structs; validation/type coercion must happen elsewhere.
- `OptionsConfig` has top-level fields (`MountProgram`, `MountOpt`, `SkipMountHome`, `UseComposefs`, etc.) that are not emitted by `GetGraphDriverOptions`; behavior depends on other code paths.
- `ForceMask` type mismatch:
  - Top-level `ForceMask` is `os.FileMode`
  - Overlay `ForceMask` is `string`
  - Potential inconsistency if both are used.
- Experimental fields (`AdditionalLayerStores`, `PullOptions`) are explicitly unstable API surface.

**Study notes**
- For behavior tracing, next files to inspect are where:
  - TOML is decoded into `OptionsConfig`
  - `GetGraphDriverOptions` is called and merged with other option sources
  - Validation/defaulting of string-typed booleans and masks occurs.

