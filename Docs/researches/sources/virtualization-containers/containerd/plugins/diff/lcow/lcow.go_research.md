# Research: sources/virtualization-containers/containerd/plugins/diff/lcow/lcow.go

Source group: `group-028565-149f73e2e4c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/diff/lcow/lcow.go`

### Purpose
Windows-only `containerd` diff plugin for LCOW layers. It implements **apply** (untar/convert a Linux layer tar stream into an `ext4` VHD at `layer.vhd`) and explicitly does **not** implement compare/export.

### Important symbols and configuration
- `init()` registers plugin:
  - Type: `plugins.DiffPlugin`
  - ID: `"windows-lcow"`
  - Requires: `plugins.MetadataPlugin`
  - Advertises platform: `OS=linux`, `Architecture=runtime.GOARCH`
- `maxLcowVhdSizeGB = 128 * 1024 * 1024 * 1024`  
  - Effective cap passed to converter (`MaximumDiskSize`) is `137,438,953,472` bytes (128 GiB).
- `windowsLcowDiff` stores `content.Store`.
- `Apply(...)`:
  - Resolves mount via `mountsToLayerAndParents` (expects exactly one mount of type `lcow-layer`).
  - Reads layer blob from content store.
  - Runs media-type processor chain until `ocispec.MediaTypeImageLayer`.
  - Streams through `io.TeeReader` to compute digest while converting tar -> ext4 VHD:
    - `tar2ext4.ConvertWhiteout`
    - `tar2ext4.AppendVhdFooter`
    - `tar2ext4.MaximumDiskSize(...)`
  - `Sync()`s file, drains trailing stream bytes, grants VM group ACL via `security.GrantVmGroupAccess`.
  - Returns canonical layer descriptor (`mediaType`, `size`, `digest`).
- `Compare(...)` returns `ErrNotImplemented`.
- `readCounter` tracks consumed byte count for returned descriptor size.

### Dependencies
- `containerd` core: `content`, `diff`, `mount`, `metadata`, plugin registry.
- Windows/LCOW specifics: `github.com/Microsoft/hcsshim/ext4/tar2ext4`, `github.com/Microsoft/go-winio/pkg/security`.
- OCI and digest: `ocispec`, `go-digest`.
- Error/logging: `errdefs`, `containerd/log`.

### Integration role
This is the LCOW layer ingestion path in containerd on Windows: it turns pulled Linux layer content into a Windows-hosted VHD artifact (`layer.vhd`) usable by LCOW runtime stacks. It is a sink-side “apply-only” diff plugin in the plugin system.

### Risks / edge cases
- Compare path unavailable by design (`ErrNotImplemented`), so tooling expecting diff export from this plugin will fail.
- `mountsToLayerAndParents` fetches parent paths but `Apply` ignores them; parents are validated/read but unused here.
- Name `maxLcowVhdSizeGB` is misleading (value is bytes/GiB-sized expression).
- Cleanup on failure removes `layer.vhd`, but `outFile.Close()` errors are not surfaced.
- Processor loop relies on processor chain behavior to eventually produce `MediaTypeImageLayer`.

### Study notes
- Key behavior is **streaming conversion + digesting in one pass** (`TeeReader` + `readCounter`), then explicit trailing-byte drain for full stream consumption correctness.
- Security step (`GrantVmGroupAccess`) is essential Windows host integration, not just filesystem conversion.
- Build tag `//go:build windows` isolates this implementation from non-Windows diff logic.

