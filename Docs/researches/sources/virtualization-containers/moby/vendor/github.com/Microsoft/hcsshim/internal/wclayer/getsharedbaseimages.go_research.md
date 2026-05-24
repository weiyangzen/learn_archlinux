# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/wclayer/getsharedbaseimages.go

Source group: `group-032928-f027cce6be01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `activatelayer.go`
- **Purpose:** Thin traced wrapper around HCS `ActivateLayer`; mounts a layer filesystem by path.
- **Key symbols/config:** `ActivateLayer(ctx, path)`, `title := "hcsshim::ActivateLayer"`, `stdDriverInfo`.
- **Dependencies:** `oc`/OpenCensus span status, `hcserror`, generated syscall `activateLayer`.
- **Integration role:** Entry-point used before filesystem access to a mounted layer; paired with `DeactivateLayer`.
- **Risks:** Pure pass-through; correctness depends on lower syscall and proper later deactivation.
- **Study notes:** Pattern repeats across many API wrappers in this package.

### `baselayerreader.go`
- **Purpose:** Streaming reader for base-layer on-disk content (`Files/` and optional `UtilityVM/Files`), exposing metadata + backup stream bytes.
- **Key symbols/config:** `baseLayerReader`, `walkUntilCancelled`, channels `result/proceed`, `Next`, `LinkInfo`, `Read`, `Close`.
- **Dependencies:** `longpath.LongAbs`, `filepath.Walk`, `winio` backup/file APIs, `openFileOrDir` from `legacy.go`, `oc` tracing.
- **Integration role:** Used by `NewLayerReader` when no parents (base layer export path).
- **Risks:** Concurrency protocol (`proceed`/`result`) is fragile if caller misuses lifecycle; special-case skip of `$Recycle.Bin`; no retries.
- **Study notes:** EOF is used as normal completion signal; utility VM traversal intentionally restricted to `UtilityVM/Files` subtree.

### `baselayerwriter.go`
- **Purpose:** Writer for constructing/importing a base layer directly on destination root.
- **Key symbols/config:** `baseLayerWriter`, `Add`, `AddLink`, `Write`, `Close`, `reapplyDirectoryTimes`.
- **Dependencies:** `safefile` relative operations, `winio` backup writer + file metadata APIs, `winapi` flags, `ProcessBaseLayer`, `ProcessUtilityVMImage`.
- **Integration role:** Returned by `NewLayerWriter` for parentless layers; finalizes layer post-processing.
- **Risks:** `Remove` unsupported (base layers cannot tombstone); timestamp correctness relies on deferred reapply; failure mid-stream sets sticky `w.err`.
- **Study notes:** Utility VM processing is gated by exact `UtilityVM/Files` presence and anti-reparse check.

### `converttobaselayer.go`
- **Purpose:** Validates/normalizes a candidate base-layer directory and runs base-layer/utility VM post-processing.
- **Key symbols/config:** `ensureHive`, `ensureBaseLayer`, `convertToBaseLayer`, `ConvertToBaseLayer`, `hiveNames`.
- **Dependencies:** `safefile`, `longpath`, `winapi` offline-registry hive APIs (`ORCreateHive/ORSaveHive`), Windows version via `RtlGetVersion`.
- **Integration role:** Prepares extracted content into usable base layer format.
- **Risks:** Assumes hive creation APIs available; utility VM validation only checks structural presence + regular BCD file (not full semantic validation).
- **Study notes:** Handles missing registry hive files by creating minimal hives, enabling downstream `ProcessBaseLayer`.

### `createlayer.go`
- **Purpose:** Creates empty read-only layer from parent.
- **Key symbols/config:** `CreateLayer(ctx, path, parent)`.
- **Dependencies:** tracing + `hcserror`; generated syscall `createLayer`.
- **Integration role:** Basic layer lifecycle primitive.
- **Risks:** No local validation of inputs/parent existence.
- **Study notes:** Standard wrapper pattern.

### `createscratchlayer.go`
- **Purpose:** Creates/populates read-write sandbox layer using full parent chain.
- **Key symbols/config:** `CreateScratchLayer`, `layerPathsToDescriptors`, `createSandboxLayer`.
- **Dependencies:** descriptor conversion in `layerutils.go`, syscall binding.
- **Integration role:** Container writable layer creation path.
- **Risks:** Parent ordering correctness is delegated to caller; descriptor generation can fail on GUID conversion.
- **Study notes:** Logs parent paths as a joined trace attribute.

### `deactivatelayer.go`
- **Purpose:** Dismounts layer previously activated.
- **Key symbols/config:** `DeactivateLayer`.
- **Dependencies:** tracing, `hcserror`, syscall `deactivateLayer`.
- **Integration role:** Counterpart to `ActivateLayer`.
- **Risks:** Error title string has `"title+"- failed"` formatting nuance; otherwise pass-through.
- **Study notes:** Lifecycle symmetry is expected externally (activate/deactivate pairing).

### `destroylayer.go`
- **Purpose:** Deletes on-disk layer artifacts.
- **Key symbols/config:** `DestroyLayer`.
- **Dependencies:** tracing, `hcserror`, syscall `destroyLayer`.
- **Integration role:** Cleanup primitive in layer lifecycle.
- **Risks:** No guard rails for accidental path targeting at this layer.
- **Study notes:** Another thin syscall wrapper.

### `doc.go`
- **Purpose:** Package-level documentation for `wclayer`.
- **Key symbols/config:** Describes legacy HCS layer management bindings and higher-level helpers.
- **Dependencies:** None.
- **Integration role:** Clarifies intent/scope.
- **Risks:** Mentions legacy API; consumers should expect compatibility constraints.
- **Study notes:** Good anchor for package purpose when navigating vendor code.

### `expandscratchsize.go`
- **Purpose:** Expands sandbox/VHD size and then extends NTFS volume to match.
- **Key symbols/config:** `ExpandScratchSize`, `expandSandboxVolume`, VHD structs (`virtualStorageType`, `openVirtualDiskParameters`), IOCTL constants.
- **Dependencies:** HCS `expandSandboxSize`, virtdisk APIs (`OpenVirtualDisk`, `AttachVirtualDisk`), `GetLayerMountPath`, `DeviceIoControl`, `GetDiskFreeSpaceEx`.
- **Integration role:** Capacity management for writable layers across legacy/CimFS paths.
- **Risks:** Direct device IOCTL logic is sensitive to assumptions (`clusterSize=4096`, `sectorSize=512`); mount path string slicing assumes non-empty path.
- **Study notes:** Explicitly compensates for cases where `PrepareLayer` is not called.

### `exportlayer.go`
- **Purpose:** Exports a layer into transport format; also defines reader abstraction and factory.
- **Key symbols/config:** `ExportLayer`, `LayerReader`, `NewLayerReader`, `legacyLayerReaderWrapper`.
- **Dependencies:** `layerPathsToDescriptors`, `exportLayer` syscall, `os.MkdirTemp`, base/legacy reader implementations.
- **Integration role:** Export + read pipeline for backup/transfer tooling.
- **Risks:** Temp export dir cleanup depends on `Close`; caller must close readers to avoid leaks.
- **Study notes:** Base layers bypass `ExportLayer` syscall and use direct filesystem reader.

### `getlayermountpath.go`
- **Purpose:** Two-call API wrapper to fetch mount path buffer from HCS.
- **Key symbols/config:** `GetLayerMountPath`, `mountPathLength`, `UTF16ToString`.
- **Dependencies:** `getLayerMountPath` syscall, tracing/logging (`log.G(ctx).Debug`).
- **Integration role:** Used by volume operations (e.g., scratch expansion).
- **Risks:** Returns empty string on zero length (ambiguous “not mounted” vs empty); depends on HCS contract.
- **Study notes:** Canonical Windows “query length then fill buffer” pattern.

### `getsharedbaseimages.go`
- **Purpose:** Retrieves metadata for shared base images from central store.
- **Key symbols/config:** `GetSharedBaseImages`.
- **Dependencies:** syscall `getBaseImages`, `interop.ConvertAndFreeCoTaskMemString`.
- **Integration role:** Discovery/registration helper for graphdriver/graph/tagstore.
- **Risks:** API returns raw serialized string payload; interpretation occurs upstream.
- **Study notes:** Uses COM-allocated memory conversion/free helper.

### `grantvmaccess.go`
- **Purpose:** Grants VM access permissions to a file path.
- **Key symbols/config:** `GrantVmAccess(vmid, filepath)`.
- **Dependencies:** syscall `grantVmAccess`, tracing/hcserror.
- **Integration role:** Security/ACL setup for VM-backed workflows.
- **Risks:** No local validation of VM ID or path semantics.
- **Study notes:** Minimal wrapper; behavior fully in vmcompute.

### `importlayer.go`
- **Purpose:** Imports transport-format layer and defines writer abstraction/factory.
- **Key symbols/config:** `ImportLayer`, `LayerWriter`, `NewLayerWriter`, `legacyLayerWriterWrapper.Close`.
- **Dependencies:** `layerPathsToDescriptors`, `importLayer` syscall, `safefile`, base/legacy writer implementations.
- **Integration role:** Primary layer creation pipeline from tar/stream-like inputs.
- **Risks:** Complex close-time sequencing (import, tombstones, links, timestamp reapply, utility VM processing); failures can leave partial state.
- **Study notes:** Base layers use `baseLayerWriter`; non-base layers stage via temp import path + legacy transport writer.

### `layerexists.go`
- **Purpose:** Checks whether layer exists/known to system.
- **Key symbols/config:** `LayerExists`, `exists uint32`.
- **Dependencies:** syscall `layerExists`, tracing/hcserror.
- **Integration role:** Preflight/guard helper in layer lifecycle.
- **Risks:** Boolean projection from uint32 is simple; deeper state (healthy/corrupt) not represented.
- **Study notes:** Records result in span attribute.

### `layerid.go`
- **Purpose:** Converts layer path basename to deterministic GUID.
- **Key symbols/config:** `LayerID`, `filepath.Split`, `NameToGuid`.
- **Dependencies:** `NameToGuid` wrapper.
- **Integration role:** Descriptor construction for parent layer chains.
- **Risks:** Depends on path naming convention containing layer name in final segment.
- **Study notes:** No filesystem access; purely name-based mapping.

### `layerutils.go`
- **Purpose:** Shared structs/helpers for syscall interfacing and layer metadata files.
- **Key symbols/config:** `driverInfo`, `stdDriverInfo`, `WC_LAYER_DESCRIPTOR`, `layerPathsToDescriptors`, `GetLayerUvmBuild`, `WriteLayerUvmBuildFile`.
- **Dependencies:** `guid`, `syscall.UTF16PtrFromString`, `logrus`, filesystem utilities.
- **Integration role:** Core glue for all syscall wrappers needing descriptors/driver info.
- **Risks:** Descriptor pointers rely on valid UTF-16 pointer creation; UVM build file write uses `0777` perms (broad).
- **Study notes:** `stdDriverInfo` flavor `1` implies fixed driver mode in this build.

### `legacy.go`
- **Purpose:** Implements legacy transport-format reader/writer, tombstones, hard links, utility VM cloning, and metadata preservation.
- **Key symbols/config:** constants (`Files`, `Hives`, `UtilityVM*`, VHD names), `legacyLayerReader`, `legacyLayerWriter`, `readTombstones`, `cloneTree`, `copyFileWithMetadata`, `pendingLink/pendingDir`.
- **Dependencies:** `winio` backup APIs, `safefile`, `winapi`, `longpath`, filesystem walk/metadata, helper `reapplyDirectoryTimes`.
- **Integration role:** Backbone for import/export of non-base layers and compatibility with legacy HCS layer format.
- **Risks:** High complexity/statefulness around reset/flush and deferred link/tombstone application; path-prefix validation is security-critical; directory reparse handling is subtle.
- **Study notes:** Utility VM handling includes copy-vs-link strategy and mutation allowlist (`mutatedUtilityVMFiles`) for server 2016 constraints.

### `nametoguid.go`
- **Purpose:** Deterministic name->GUID conversion via HCS algorithm.
- **Key symbols/config:** `NameToGuid`.
- **Dependencies:** syscall `nameToGuid`, `guid` package, tracing/hcserror.
- **Integration role:** Ensures consistent layer identifiers across clients.
- **Risks:** Entirely dependent on vmcompute behavior; wrapper adds little logic.
- **Study notes:** Used transitively by `LayerID` and descriptor generation.

### `preparelayer.go`
- **Purpose:** Enables filesystem filter on mounted RW layer with parent descriptors.
- **Key symbols/config:** `PrepareLayer`, global `prepareLayerLock`.
- **Dependencies:** descriptor generation, syscall `prepareLayer`, tracing/hcserror.
- **Integration role:** Required before ordinary filesystem interaction with scratch layer.
- **Risks:** Global mutex serializes prepares process-wide (workaround for Windows bug), potential throughput bottleneck.
- **Study notes:** Comment documents timeout mitigation rationale.

### `processimage.go`
- **Purpose:** Post-processes extracted base/utility VM images via HCS.
- **Key symbols/config:** `ProcessBaseLayer`, `ProcessUtilityVMImage`.
- **Dependencies:** syscalls `processBaseImage`/`processUtilityImage`, tracing.
- **Integration role:** Finalization stage after content extraction/import.
- **Risks:** Errors wrapped as `os.PathError`; caller must ensure expected directory layout (`<path>\Files` semantics).
- **Study notes:** Invoked from base conversion/writer close paths.

### `unpreparelayer.go`
- **Purpose:** Disables filesystem filter on RW layer.
- **Key symbols/config:** `UnprepareLayer`.
- **Dependencies:** syscall `unprepareLayer`, tracing/hcserror.
- **Integration role:** Cleanup counterpart to `PrepareLayer`.
- **Risks:** Pass-through; depends on caller honoring prepare/unprepare lifecycle.
- **Study notes:** Symmetric API wrapper pattern.

### `wclayer.go`
- **Purpose:** Declares `//sys` bindings and generation directive for Windows DLL procedures.
- **Key symbols/config:** `go:generate mkwinsyscall`, syscall signatures for vmcompute/virtdisk/kernel32, `_guid` alias.
- **Dependencies:** go-winio toolchain, Windows APIs (`vmcompute.dll`, `virtdisk.dll`, `GetDiskFreeSpaceExW`).
- **Integration role:** Single source of truth for generated syscall stubs used by all wrappers.
- **Risks:** Signature drift vs OS APIs would break generated calls; requires regeneration discipline.
- **Study notes:** Distinguishes HRESULT-style vmcompute calls from nonzero-fail virtdisk calls.

### `zsyscall_windows.go`
- **Purpose:** Generated low-level syscall glue implementing wrappers declared in `wclayer.go`.
- **Key symbols/config:** `NewLazySystemDLL/NewProc`, per-API wrapper methods, HRESULT normalization (`0x00070000` masking), `errnoErr` boxing.
- **Dependencies:** `syscall`, `unsafe`, `x/sys/windows`, loaded DLL procs.
- **Integration role:** Runtime bridge from Go methods to native Windows APIs.
- **Risks:** Generated code not meant for manual edits; runtime failures surface via `Find()`/HRESULT mapping and may be opaque.
- **Study notes:** Handles UTF-16 conversion, slice-to-pointer marshalling for descriptor arrays, and consistent error mapping across APIs.

