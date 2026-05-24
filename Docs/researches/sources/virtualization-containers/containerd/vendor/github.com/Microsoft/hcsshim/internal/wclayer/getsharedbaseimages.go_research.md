# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/getsharedbaseimages.go

Source group: `group-028681-6d85cd75b12c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/activatelayer.go`
- **Purpose:** Public wrapper to mount/activate a Windows layer by path.
- **Important symbols/config:** `ActivateLayer`, `title := "hcsshim::ActivateLayer"`, `stdDriverInfo`, Windows-only build tag.
- **Dependencies:** `oc`/OpenCensus tracing, `hcserror`, low-level `activateLayer` syscall stub.
- **Integration role:** Entry point used before container filesystem use; paired with `DeactivateLayer`.
- **Risks:** Relies on lower syscall behavior; path correctness and layer state preconditions are external.
- **Study notes:** Pattern repeats across many wrappers: span start/end, attributes, syscall call, wrap error.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/baselayerreader.go`
- **Purpose:** Stream reader for base layer filesystem contents using backup APIs.
- **Important symbols/config:** `baseLayerReader`, async walk channels (`result`, `proceed`), `Next/Read/Close`, `UtilityVMPath`/`UtilityVMFilesPath`, recycle-bin skip.
- **Dependencies:** `go-winio` backup/file info APIs, `longpath`, `openFileOrDir`, OpenCensus span lifecycle.
- **Integration role:** Used by `NewLayerReader` when `len(parentLayerPaths)==0` (base-layer export path).
- **Risks:** Channel coordination can deadlock if caller violates `Next/Close` protocol; Windows metadata/privilege behavior sensitive.
- **Study notes:** Walk emits `io.EOF` through result channel as terminal marker; file handle reset logic is central.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/baselayerwriter.go`
- **Purpose:** Writer for constructing/importing base layers directly on disk.
- **Important symbols/config:** `baseLayerWriter`, `Add/AddLink/Write/Close`, `reapplyDirectoryTimes`, `hasUtilityVM`.
- **Dependencies:** `go-winio` backup writer/basic info, `safefile`, `winapi`, `ProcessBaseLayer`, `ProcessUtilityVMImage`.
- **Integration role:** Returned by `NewLayerWriter` for base layers (no parents).
- **Risks:** Timestamp restoration order is correctness-critical; partial failures can leave partially written state.
- **Study notes:** `Remove` intentionally unsupported (`base layer cannot have tombstones`).

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/converttobaselayer.go`
- **Purpose:** Validate/repair candidate base layer structure and post-process it.
- **Important symbols/config:** `ensureHive`, `ensureBaseLayer`, `hiveNames`, `ConvertToBaseLayer`.
- **Dependencies:** `safefile`, `longpath`, `winapi` offline-registry hive APIs (`ORCreateHive/ORSaveHive`), `windows.RtlGetVersion`.
- **Integration role:** One-shot conversion pipeline for extracted base layer content + optional UtilityVM.
- **Risks:** Assumes valid Windows hive/image semantics; UtilityVM validation is structural, not full semantic validation.
- **Study notes:** Explicitly guards against reparse-point abuse before UtilityVM processing.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/createlayer.go`
- **Purpose:** Create empty read-only layer from a parent.
- **Important symbols/config:** `CreateLayer(path,parent)` -> `createLayer(&stdDriverInfo, ...)`.
- **Dependencies:** tracing (`oc`), error wrapper (`hcserror`), generated syscall.
- **Integration role:** Thin orchestration API used by higher container snapshot/layer managers.
- **Risks:** Parent/path validity and existence checks are delegated to lower HCS API.
- **Study notes:** Canonical wrapper pattern with structured span attributes.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/createscratchlayer.go`
- **Purpose:** Create read-write scratch/sandbox layer from full parent chain.
- **Important symbols/config:** `CreateScratchLayer`, `layerPathsToDescriptors`, `createSandboxLayer`.
- **Dependencies:** descriptor construction (`LayerID`/GUID conversion), tracing/error wrappers.
- **Integration role:** Core path for writable container layer setup.
- **Risks:** Parent ordering/identity correctness is critical; bad descriptor chain breaks layer composition.
- **Study notes:** Parent list is emitted into tracing as comma-separated string.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/deactivatelayer.go`
- **Purpose:** Unmount/deactivate an activated layer.
- **Important symbols/config:** `DeactivateLayer`, `deactivateLayer` syscall.
- **Dependencies:** `oc`, `hcserror`.
- **Integration role:** Lifecycle counterpart to `ActivateLayer`.
- **Risks:** Error title includes `"- failed"` variant; caller should treat as teardown failure with potential mounts left.
- **Study notes:** Same lightweight wrapper style as other lifecycle calls.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/destroylayer.go`
- **Purpose:** Remove layer on-disk artifacts, including containing folder.
- **Important symbols/config:** `DestroyLayer`, `destroyLayer` syscall.
- **Dependencies:** tracing/error wrapper stack.
- **Integration role:** Final cleanup in snapshot lifecycle.
- **Risks:** Destructive call; safe sequencing with unprepare/deactivate is external.
- **Study notes:** Minimal shim; behavior mostly determined by `vmcompute.DestroyLayer`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/doc.go`
- **Purpose:** Package-level description: bindings to legacy HCS layer APIs plus higher-level helpers.
- **Important symbols/config:** `package wclayer` doc comment only.
- **Dependencies:** None at runtime.
- **Integration role:** Clarifies package boundary and intent.
- **Risks:** No code.
- **Study notes:** Confirms this directory is legacy-API-centric, not a general filesystem library.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/expandscratchsize.go`
- **Purpose:** Expand sandbox VHD and then expand contained volume.
- **Important symbols/config:** `ExpandScratchSize`, `expandSandboxVolume`, VHD structs (`virtualStorageType`, `openVirtualDiskParameters`), IOCTL constants.
- **Dependencies:** generated virtdisk/kernel32 syscall bindings, `GetLayerMountPath`, `os/syscall/unsafe`.
- **Integration role:** Capacity management for writable container layers, including non-legacy paths.
- **Risks:** Direct `DeviceIoControl` + raw constants; assumes mount path non-empty and NTFS cluster math validity.
- **Study notes:** Intentionally performs both logical layer expansion and filesystem volume expansion for compatibility.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/exportlayer.go`
- **Purpose:** Export layer to transport format; define `LayerReader` API and constructor.
- **Important symbols/config:** `ExportLayer`, `LayerReader`, `NewLayerReader`, `legacyLayerReaderWrapper`.
- **Dependencies:** `layerPathsToDescriptors`, `ExportLayer` syscall wrapper, `os.MkdirTemp`, base/legacy readers.
- **Integration role:** Read path for serializing layers for transfer/import.
- **Risks:** Temp export dir cleanup depends on close/error paths; SeBackupPrivilege required.
- **Study notes:** Base layers bypass export transport path and use `baseLayerReader` directly.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/getlayermountpath.go`
- **Purpose:** Query mounted access path for a layer.
- **Important symbols/config:** two-call pattern with `mountPathLength` then buffer allocation.
- **Dependencies:** `getLayerMountPath` syscall, UTF16 conversion, tracing + internal logging.
- **Integration role:** Used by volume operations (e.g., scratch expansion) and mount introspection.
- **Risks:** API contract depends on correct size semantics; returns empty string when length is zero.
- **Study notes:** Classic Win32 buffer-query idiom.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/getsharedbaseimages.go`
- **Purpose:** Enumerate shared base images from central image store.
- **Important symbols/config:** `GetSharedBaseImages`, `getBaseImages`, `interop.ConvertAndFreeCoTaskMemString`.
- **Dependencies:** HCS syscall, COM memory conversion/free helper.
- **Integration role:** Discovery path for registering common images.
- **Risks:** Returned blob is opaque string payload; schema interpretation is elsewhere.
- **Study notes:** Memory ownership transfer is explicit via `ConvertAndFreeCoTaskMemString`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/grantvmaccess.go`
- **Purpose:** Grant VM access ACLs on a file/path.
- **Important symbols/config:** `GrantVmAccess(vmid, filepath)`.
- **Dependencies:** `grantVmAccess` syscall, tracing/error wrappers.
- **Integration role:** Permission bridge for VM-layer interaction.
- **Risks:** Mis-targeted `vmid` or path can cause runtime permission failures later.
- **Study notes:** No local validation; assumes caller pre-validates identity/path.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/importlayer.go`
- **Purpose:** Import transport-format layer and expose `LayerWriter` API/constructor.
- **Important symbols/config:** `ImportLayer`, `LayerWriter`, `NewLayerWriter`, `legacyLayerWriterWrapper.Close`.
- **Dependencies:** `layerPathsToDescriptors`, base/legacy writers, `safefile`, `ProcessUtilityVMImage`.
- **Integration role:** Main write path for reconstructed layers (base and non-base).
- **Risks:** Complex close path: import, tombstone removal, hard-link replay, timestamp reapply; partial failure handling matters.
- **Study notes:** UtilityVM handling and directory-time restoration order are explicitly documented for correctness.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/layerexists.go`
- **Purpose:** Check existence/registration of layer by path.
- **Important symbols/config:** `LayerExists`, out-param `exists uint32`.
- **Dependencies:** `layerExists` syscall, tracing/error wrapper.
- **Integration role:** Guard checks in layer lifecycle orchestration.
- **Risks:** Boolean reflects HCS knowledge, not necessarily full on-disk integrity.
- **Study notes:** Adds span attribute `layer-exists` for observability.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/layerid.go`
- **Purpose:** Derive layer GUID from final path component.
- **Important symbols/config:** `LayerID`, `filepath.Split`, `NameToGuid`.
- **Dependencies:** `go-winio/pkg/guid`, `NameToGuid` wrapper.
- **Integration role:** Key step for building parent descriptor arrays.
- **Risks:** Assumes directory naming matches HCS name-to-GUID convention.
- **Study notes:** No syscall here except through `NameToGuid`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/layerutils.go`
- **Purpose:** Shared structs/helpers for syscall interop and utility metadata files.
- **Important symbols/config:** `driverInfo`, `stdDriverInfo`, `WC_LAYER_DESCRIPTOR`, `layerPathsToDescriptors`, `GetLayerUvmBuild`, `WriteLayerUvmBuildFile`.
- **Dependencies:** UTF16 conversion, `guid`, filesystem I/O, `logrus`.
- **Integration role:** Foundation for nearly all HCS wrapper calls requiring descriptors/driver info.
- **Risks:** Descriptor order/path correctness critical; `WriteLayerUvmBuildFile` uses permissive mode `0777`.
- **Study notes:** Comments preserve C struct layouts expected by vmcompute ABI.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/legacy.go`
- **Purpose:** Core legacy transport-format reader/writer implementation (including tombstones, links, UtilityVM cloning).
- **Important symbols/config:** constants (`Files`, `Hives`, `UtilityVM*`, VHD names), `legacyLayerReader`, `legacyLayerWriter`, `cloneTree`, `copyFileWithMetadata`, tombstone parsing.
- **Dependencies:** `go-winio` backup streams, `safefile`, `longpath`, Windows file attributes, hard-link APIs.
- **Integration role:** Backend for non-base `NewLayerReader`/`NewLayerWriter` flows and import/export compatibility.
- **Risks:** High complexity/statefulness; ordering bugs can corrupt metadata or links; sensitive to reparse points and privilege model.
- **Study notes:** Strong emphasis on preserving metadata/timestamps and replaying deferred operations after `ImportLayer`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/nametoguid.go`
- **Purpose:** Convert stable object name to HCS-compatible GUID.
- **Important symbols/config:** `NameToGuid`, underlying `nameToGuid` syscall.
- **Dependencies:** `go-winio/pkg/guid`, tracing/error wrapper.
- **Integration role:** Identity normalization for layer descriptor generation.
- **Risks:** Caller name normalization policy is external; differing names imply differing GUIDs.
- **Study notes:** Adds GUID string to trace for auditability.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/preparelayer.go`
- **Purpose:** Enable filesystem filter on mounted RW layer.
- **Important symbols/config:** `PrepareLayer`, global `prepareLayerLock sync.Mutex`.
- **Dependencies:** descriptor builder, `prepareLayer` syscall.
- **Integration role:** Required precondition before normal filesystem I/O in writable layer.
- **Risks:** Global lock serializes calls (workaround for Windows bug), potential throughput bottleneck.
- **Study notes:** Lock is explicitly temporary/defensive per comment.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/processimage.go`
- **Purpose:** Post-process extracted base layer or UtilityVM image.
- **Important symbols/config:** `ProcessBaseLayer`, `ProcessUtilityVMImage`, wrap errors as `os.PathError`.
- **Dependencies:** `processBaseImage`/`processUtilityImage` vmcompute calls, tracing.
- **Integration role:** Finalization step used by convert/import writers.
- **Risks:** External HCS processing semantics opaque; failures likely indicate malformed extracted content.
- **Study notes:** Thin wrappers with consistent observability.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/unpreparelayer.go`
- **Purpose:** Disable filesystem filter for RW layer.
- **Important symbols/config:** `UnprepareLayer`, `unprepareLayer` syscall.
- **Dependencies:** tracing/error wrapper.
- **Integration role:** Teardown counterpart to `PrepareLayer`.
- **Risks:** Skipping this can leave layer in incorrect state for cleanup/remount.
- **Study notes:** Minimal lifecycle wrapper.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/wclayer.go`
- **Purpose:** Syscall declaration hub for vmcompute/virtdisk/kernel32 functions; generator source.
- **Important symbols/config:** `//go:generate mkwinsyscall`, `//sys` signatures, alias `_guid = guid.GUID`.
- **Dependencies:** codegen toolchain and Windows DLL exports (`vmcompute.dll`, `virtdisk.dll`, `kernel32`).
- **Integration role:** Defines ABI contracts consumed by all higher wrappers.
- **Risks:** Signature mismatch with Windows API would break runtime behavior; generated file must stay in sync.
- **Study notes:** Clear separation between declarative syscall specs and generated call bodies.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/wclayer/zsyscall_windows.go`
- **Purpose:** Generated implementations of syscall wrappers declared in `wclayer.go`.
- **Important symbols/config:** lazy DLL/proc loaders, UTF16 marshaling, HRESULT translation logic, slice-to-pointer handling.
- **Dependencies:** `golang.org/x/sys/windows`, `syscall`, `unsafe`, Windows DLL availability.
- **Integration role:** Runtime bridge from Go helpers to native APIs.
- **Risks:** Generated low-level code is fragile to manual edits; error conversion logic (`errnoErr`, HRESULT normalization) is subtle.
- **Study notes:** Not intended for manual modification; best studied as ABI glue and error marshaling reference.

