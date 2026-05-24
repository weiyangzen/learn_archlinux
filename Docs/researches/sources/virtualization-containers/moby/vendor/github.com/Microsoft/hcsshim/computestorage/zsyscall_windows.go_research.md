# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/zsyscall_windows.go

Source group: `group-032903-264817e5c511`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/attach.go`
- **Purpose:** Public wrappers to attach storage filters to writable layers (`AttachLayerStorageFilter`, `AttachOverlayFilter`).
- **Important symbols/configuration:** `LayerData` JSON payload; overlay filter types are expected via `LayerData.FilterType` (see schema comment in code).
- **Dependencies:** `internal/oc` + OpenCensus tracing, `encoding/json`, generated syscalls `hcsAttachLayerStorageFilter`/`hcsAttachOverlayFilter`, `pkg/errors`.
- **Integration role:** Converts Go structs into HCS API JSON contract and records trace attributes (`layerPath`/`volumePath`) for observability.
- **Risks:** JSON/schema mismatch with platform API; path formatting assumptions (platform appends trailing `\`); limited validation before syscall.
- **Study notes:** Compare attach flow with detach flow and confirm caller passes correct `FilterType` for overlay mode.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/destroy.go`
- **Purpose:** `DestroyLayer` deletes a container layer via HCS.
- **Important symbols/configuration:** Single required input `layerPath`.
- **Dependencies:** Tracing (`internal/oc`, OpenCensus), generated `hcsDestroyLayer`, `pkg/errors`.
- **Integration role:** Thin deletion boundary from higher-level layer lifecycle code into `computestorage.dll`.
- **Risks:** Destructive call with no pre-checks/guardrails in wrapper; failure handling is only error propagation.
- **Study notes:** Validate how callers ensure layer is detached/unmounted before destroy.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/detach.go`
- **Purpose:** Detaches previously attached storage/overlay filters.
- **Important symbols/configuration:** `DetachOverlayFilter` builds minimal `LayerData{FilterType: ...}` JSON rather than using full layer list.
- **Dependencies:** `internal/hcs/schema2` for `FileSystemFilterType`, tracing, JSON marshal, generated `hcsDetach*` syscalls.
- **Integration role:** Symmetric counterpart to `attach.go`; enables cleanup/reconfiguration paths.
- **Risks:** Wrong `filterType` can target wrong filter behavior; wrapper does not verify attach state before detach.
- **Study notes:** Confirm supported filter enum values in `schema2/layer.go` and caller-side compatibility checks.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/export.go`
- **Purpose:** Exports a layer to a folder with parent-layer metadata and options.
- **Important symbols/configuration:** `ExportLayerOptions` JSON (currently `IsWritableLayer`), `LayerData` JSON, `layerPath` + `exportFolderPath`.
- **Dependencies:** JSON marshal, tracing, generated `hcsExportLayer`.
- **Integration role:** Serializes both topology (`LayerData`) and behavior (`options`) into HCS export contract.
- **Risks:** Export behavior depends on correct parent chain/options; wrapper assumes destination folder validity is handled externally.
- **Study notes:** Inspect call sites to see when writable-vs-readonly export is chosen.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/format.go`
- **Purpose:** Formats a writable-layer VHD handle for container use.
- **Important symbols/configuration:** `FormatWritableLayerVhd(ctx, vhdHandle windows.Handle)`; comment documents OS-level API contract change (WS2019 vs newer).
- **Dependencies:** Windows handle type (`x/sys/windows`), tracing, generated `hcsFormatWritableLayerVhd`.
- **Integration role:** Normalizes formatting entrypoint for helper workflows that create base/diff disks.
- **Risks:** Passing wrong handle kind for host OS build can fail; wrapper itself has no runtime build-branch logic.
- **Study notes:** Track where handles come from (`CreateFile` vs virtdisk APIs) in caller stack.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/helpers.go`
- **Purpose:** Higher-level orchestration helpers for creating base + differencing VHDX layouts for container and UtilityVM layers.
- **Important symbols/configuration:** `defaultVHDXBlockSizeInMB=1`; `SetupContainerBaseLayer`; `SetupUtilityVMBaseLayer`; uses `OsLayerOptions{Type: Container|VM}`; removes existing artifacts before rebuild.
- **Dependencies:** `go-winio/vhd` (create/attach/detach/diff disk), `internal/memory` (GiB/MiB sizing), `internal/security` (`GrantVmGroupAccess`), `syscall.CloseHandle`, `FormatWritableLayerVhd`, `SetupBaseOSLayer`.
- **Integration role:** Bridges raw HCS layer APIs with concrete disk provisioning workflow and ACL preparation required for VM/container runtime use.
- **Risks:** Deletes existing paths eagerly; partial-failure cleanup may still leave residue; handle lifecycle is critical; order constraints differ between container vs VM setup.
- **Study notes:** Review idempotency expectations and permissions model (`GrantVmGroupAccess`) in runtime components that consume these disks.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/import.go`
- **Purpose:** Imports a layer from source folder into destination layer path.
- **Important symbols/configuration:** `LayerData` JSON contains parent information.
- **Dependencies:** tracing, JSON marshal, generated `hcsImportLayer`.
- **Integration role:** Inverse path of export; reconstructs layer state in local storage.
- **Risks:** Correctness depends on parent metadata integrity and source folder contents; wrapper performs no structural validation.
- **Study notes:** Pair with export format expectations and verify compatibility across host versions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/initialize.go`
- **Purpose:** Initializes writable container layer metadata/state.
- **Important symbols/configuration:** `hcsInitializeWritableLayer(layerPath, layerDataJSON, "")`; explicit note that options are unused as of RS5.
- **Dependencies:** tracing, JSON marshal, generated init syscall.
- **Integration role:** Prepares writable layer before filter attach/mount workflows.
- **Risks:** Typo in wrapped error message (`intitialize`) is minor but searchable noise; options contract may change in future OS versions.
- **Study notes:** Check sequence assumptions in callers (initialize before attach vs after).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/mount.go`
- **Purpose:** Returns mount path for writable-layer virtual disk handle.
- **Important symbols/configuration:** `GetLayerVhdMountPath`; converts and frees COM-allocated string via `interop.ConvertAndFreeCoTaskMemString`.
- **Dependencies:** generated `hcsGetLayerVhdMountPath`, `internal/interop`, tracing.
- **Integration role:** Exposes mount discovery needed after VHD attach/setup operations.
- **Risks:** Handle validity/lifetime must be managed by caller; relies on correct memory-free helper for returned pointer.
- **Study notes:** Confirm all callers treat returned path as volume path format expected by other APIs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/setup.go`
- **Purpose:** Sets up base OS layer/volume for container or VM usage.
- **Important symbols/configuration:** `SetupBaseOSLayer` takes `vhdHandle` semantics based on `OsLayerOptions.Type`; `SetupBaseOSVolume` gated by `osversion.Build() >= 19645`.
- **Dependencies:** tracing, JSON marshal, generated `hcsSetupBaseOSLayer` and `hcsSetupBaseOSVolume`, `osversion`.
- **Integration role:** Core HCS setup calls used by helper orchestration and potentially other layer provisioning paths.
- **Risks:** Build-gated API availability; wrong handle/type combinations cause runtime failure; assumes app manifest/version reporting correctness per comment.
- **Study notes:** Verify host build detection reliability in deployment environment and fallback behavior when volume API unavailable.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/storage.go`
- **Purpose:** Package contract and syscall declarations for `computestorage.dll` wrappers.
- **Important symbols/configuration:** `//sys` declarations; `go:generate` using `mkwinsyscall`; core types `LayerData`, `ExportLayerOptions`, `OsLayerType`, `OsLayerOptions`.
- **Dependencies:** `internal/hcs/schema2` aliases (`Version`, `Layer`, `FileSystemFilterType`), generated file linkage.
- **Integration role:** Single source of truth for API surface and JSON schema between Go wrapper code and generated syscall glue.
- **Risks:** Contract drift if declarations/types change without regenerating `zsyscall_windows.go`; optional JSON fields may hide missing required data at runtime.
- **Study notes:** Track schema ownership in `schema2` and regeneration workflow in vendored updates.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/computestorage/zsyscall_windows.go`
- **Purpose:** Generated Windows syscall glue that loads `computestorage.dll` procedures and marshals Go strings/handles to UTF-16/raw pointers.
- **Important symbols/configuration:** `windows.NewLazySystemDLL("computestorage.dll")`; per-proc `Find()`; HRESULT-to-`syscall.Errno` mapping in each wrapper; helper `errnoErr`.
- **Dependencies:** `syscall`, `unsafe`, `x/sys/windows`; generated from `storage.go` directives.
- **Integration role:** Lowest-level execution boundary; all high-level package methods ultimately call these functions.
- **Risks:** Generated code must match declarations exactly; pointer/UTF-16 conversion errors surface early; limited error enrichment at this layer.
- **Study notes:** Treat as generated artifact; focus manual review on declaration source (`storage.go`) and regeneration process rather than direct edits.

