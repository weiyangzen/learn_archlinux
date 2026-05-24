# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/zsyscall_windows.go

Source group: `group-028652-ec5ed6b24003`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/attach.go`
- **Purpose:** High-level wrappers to attach writable-layer filters (`AttachLayerStorageFilter`, `AttachOverlayFilter`) via HCS APIs.
- **Important symbols/config:** `LayerData` JSON payload; overlay path argument is `volumePath`; tracing title strings (`hcsshim::...`).
- **Dependencies:** `internal/oc` for span lifecycle/status, `opencensus/trace` attributes, `encoding/json`, generated syscall shims (`hcsAttach*`), `pkg/errors`.
- **Integration role:** Called after writable layer prep to activate filesystem filter stack (WCIFS/UnionFS support exposed through `LayerData.FilterType`).
- **Risks:** Invalid `LayerData` JSON shape or mismatched filter type can fail late in syscall; path normalization (trailing `\`) is delegated to platform, so caller path hygiene still matters.
- **Study notes:** Pattern here repeats across package: start span, marshal payload, call `hcs...`, wrap HRESULT-derived error.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/destroy.go`
- **Purpose:** `DestroyLayer` removes a container layer via `hcsDestroyLayer`.
- **Important symbols/config:** Single input `layerPath`; trace attribute logs target path.
- **Dependencies:** `internal/oc`, `trace`, `pkg/errors`, generated syscall wrapper.
- **Integration role:** Cleanup endpoint in layer lifecycle after detach/unmount/export workflows.
- **Risks:** Destructive call with minimal guards; caller must ensure layer is not in active use.
- **Study notes:** Thin wrapper, consistent observability/error contract with other operations.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/detach.go`
- **Purpose:** Removes storage/overlay filters from writable layers.
- **Important symbols/config:** `DetachOverlayFilter` builds minimal `LayerData` containing only `FilterType` before JSON marshal.
- **Dependencies:** `hcsschema.FileSystemFilterType`, `encoding/json`, `internal/oc`, `trace`, `pkg/errors`, generated `hcsDetach*`.
- **Integration role:** Complement of `attach.go`; expected during teardown or filter switching.
- **Risks:** Wrong `filterType` can target wrong filter path; detach ordering relative to container/layer usage is caller-sensitive.
- **Study notes:** Overlay detach API shape requires JSON payload even when only type is needed.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/export.go`
- **Purpose:** `ExportLayer` serializes layer metadata/options and invokes HCS export.
- **Important symbols/config:** `ExportLayerOptions` marshaled separately from `LayerData`; `exportFolderPath` must already exist (per comment).
- **Dependencies:** `encoding/json`, tracing helpers, syscall `hcsExportLayer`.
- **Integration role:** Produces portable layer artifact for distribution/backup/import.
- **Risks:** Two JSON payloads increase compatibility surface; no local validation of option semantics.
- **Study notes:** Good reference for multi-payload HCS calls in this package.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/format.go`
- **Purpose:** Formats a VHD for writable container-layer usage.
- **Important symbols/config:** `FormatWritableLayerVhd(ctx, windows.Handle)`; comment documents OS behavior change (WS2019 vs newer handle expectations).
- **Dependencies:** `golang.org/x/sys/windows`, tracing, syscall `hcsFormatWritableLayerVhd`.
- **Integration role:** Core primitive used by helper workflows before base layer setup.
- **Risks:** Handle type/source mismatch across Windows versions can cause opaque failures.
- **Study notes:** OS-version caveat is critical for debugging cross-host behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/helpers.go`
- **Purpose:** End-to-end helpers to create base+diff VHDX pairs for container layers and UtilityVM layers.
- **Important symbols/config:** `SetupContainerBaseLayer`, `SetupUtilityVMBaseLayer`; `defaultVHDXBlockSizeInMB=1`; `OsLayerOptions.Type` set to `Container` or `Vm`; cleanup-on-error defer blocks.
- **Dependencies:** `go-winio/vhd` (create/attach/detach/diff), `internal/memory` (GiB/MiB), `internal/security` (VM group ACL), `syscall`/`windows.Handle`, `os/filepath`.
- **Integration role:** Bridges disk provisioning + HCS setup (`SetupBaseOSLayer`) + ACL hardening into reusable orchestration used by higher-level runtime setup.
- **Risks:** Aggressive pre-delete of existing artifacts (`RemoveAll`) can remove previous state; ordering is strict (close handle before container `SetupBaseOSLayer`; attach required for VM path); partial failure may leave inconsistent filesystem state if external processes hold files.
- **Study notes:** Most operationally complex file in package; captures lifecycle invariants not expressed in syscall wrappers.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/import.go`
- **Purpose:** `ImportLayer` imports layer content from source folder into target layer path.
- **Important symbols/config:** Marshaled `LayerData` carries parent-chain metadata.
- **Dependencies:** JSON, tracing, `hcsImportLayer`, `pkg/errors`.
- **Integration role:** Inverse of export for layer restoration/materialization.
- **Risks:** Source folder assumptions are external; parent metadata mismatch can break downstream attach/initialize.
- **Study notes:** Follows same wrapper template as export/attach/initialize.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/initialize.go`
- **Purpose:** Initializes writable layer metadata/state using parent layer data.
- **Important symbols/config:** Calls `hcsInitializeWritableLayer(layerPath, layerDataJSON, "")`; options hardcoded empty because platform ignores options as of RS5.
- **Dependencies:** JSON, tracing, syscall wrapper.
- **Integration role:** Early writable-layer lifecycle step before filter attach/mount operations.
- **Risks:** Comment indicates latent API surface (`options`) that could become meaningful on future platforms.
- **Study notes:** Typo in wrapped error string (`intitialize`) is minor but useful for log grep accuracy awareness.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/mount.go`
- **Purpose:** Resolves mounted volume path from writable layer VHD handle.
- **Important symbols/config:** `GetLayerVhdMountPath`; uses `interop.ConvertAndFreeCoTaskMemString` for ownership-safe conversion/free.
- **Dependencies:** `internal/interop`, tracing, `windows.Handle`, syscall `hcsGetLayerVhdMountPath`.
- **Integration role:** Provides mount-path discovery for subsequent filesystem operations.
- **Risks:** Handle validity/lifetime critical; incorrect ownership handling would leak memory, but helper abstracts this.
- **Study notes:** Only function here that receives allocated string from HCS and explicitly frees via interop helper.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/setup.go`
- **Purpose:** Exposes base OS preparation APIs for layer path (`SetupBaseOSLayer`) and volume path (`SetupBaseOSVolume`).
- **Important symbols/config:** `OsLayerOptions` JSON; build gate in `SetupBaseOSVolume` (`osversion.Build() < 19645` rejects call).
- **Dependencies:** `osversion`, tracing, JSON, `windows.Handle`, generated setup syscalls.
- **Integration role:** Central setup primitives consumed directly and by `helpers.go`.
- **Risks:** Build detection relies on process manifest behavior (noted in comment); wrong `vhdHandle` semantics by layer type can fail setup.
- **Study notes:** Volume API is explicitly newer-path; code preserves backward compatibility with fast fail.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/storage.go`
- **Purpose:** Package contract file: syscall declarations, core types, option structs/constants.
- **Important symbols/config:** `//sys` declarations for all HCS entry points; `LayerData`, `ExportLayerOptions`, `OsLayerType{Container,Vm}`, `OsLayerOptions` flags (`DisableCiCacheOptimization`, `SkipUpdateBcdForBoot`).
- **Dependencies:** `internal/hcs/schema2` aliases (`Version`, `Layer`, `FileSystemFilterType`); `go:generate` uses `mkwinsyscall`.
- **Integration role:** Schema boundary between Go callers and `computestorage.dll`.
- **Risks:** JSON tags/field names are wire contract; changes here are compatibility-sensitive.
- **Study notes:** Best starting point to understand all API surface and generated binding source.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/computestorage/zsyscall_windows.go`
- **Purpose:** Generated Windows syscall binding layer for `computestorage.dll`.
- **Important symbols/config:** `windows.NewLazySystemDLL("computestorage.dll")`; per-proc lazy lookup; UTF-16 conversions; HRESULT-to-`syscall.Errno` mapping including facility unwrapping (`0x00070000` mask).
- **Dependencies:** `syscall`, `unsafe`, `golang.org/x/sys/windows`.
- **Integration role:** Low-level transport used by all high-level wrappers; isolates ABI/marshalling details.
- **Risks:** Generated file should not be hand-edited; behavior tied to exact DLL export names and calling conventions; missing proc discovery fails at runtime.
- **Study notes:** Error mapping logic explains why callers receive `Errno`-style errors wrapped by `pkg/errors`; useful for deep diagnostics and regeneration workflows.

