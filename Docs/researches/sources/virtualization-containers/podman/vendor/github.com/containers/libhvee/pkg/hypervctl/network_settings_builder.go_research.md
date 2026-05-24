# Research: sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/network_settings_builder.go

Source group: `group-035150-66ef72203363`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/diskdrive_settings.go`
- **Purpose:** Defines synthetic disk drive settings and attaches a VHD resource to an existing synthetic disk drive.
- **Key symbols/config:** `SyntheticDiskDriveType`, `SyntheticDiskDriveSettings`, `DefineVirtualHardDisk`, internal `diskAssociation` contract, `createDiskResourceInternal`.
- **Dependencies:** `wmiext.Service`, `NewLocalHyperVService`, `populateDefaults`, `createResourceSettingGeneric`, `addResource`.
- **Integration role:** Used after SCSI controller + disk drive creation to bind a virtual hard disk file (`HostResource`) into VM settings.
- **Risks/notes:** Callback mutation (`beforeAdd`) can override defaults; multiple WMI round-trips per resource; error propagation is direct with little contextual wrapping.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/drive_settings_builder.go`
- **Purpose:** Fluent builder chain for storage topology (SCSI controller -> synthetic disk/DVD drive -> backing disk).
- **Key symbols/config:** `DriveSettingsBuilder`, `ControllerSettingsBuilder`, `Synthetic*Builder`, `Finish()` navigation methods, `Complete()` final error check.
- **Dependencies:** `SystemSettings.AddScsiController`, `ScsiControllerSettings.AddSynthetic*Drive`, `DefineVirtualHardDisk`, `DefineVirtualDvdDisk`.
- **Integration role:** Central orchestration API for VM disk layout in creation flow (`vm.NewVirtualMachine`).
- **Risks/notes:** Error state is sticky and cascades through parent builders; pointer capture via `Get()` is useful but can expose partially initialized state when earlier steps fail.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/dvddrive_settings.go`
- **Purpose:** Defines synthetic DVD drive settings and attaches an ISO-like virtual DVD disk resource.
- **Key symbols/config:** `SyntheticDvdDriveType`, `SyntheticDvdDriveSettings`, `DefineVirtualDvdDisk`.
- **Dependencies:** Shared `createDiskResourceInternal`, `VirtualDvdDiskType`.
- **Integration role:** Optional media attach path for cloud-init/installer ISO in VM creation.
- **Risks/notes:** No pre-add customization callback (unlike VHD path), so less flexibility for advanced settings.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/error.go`
- **Purpose:** Central Hyper-V specific error constants and translation helpers.
- **Key symbols/config:** VM lifecycle errors (`ErrMachineAlreadyRunning`, etc.), `DestroySystemResult.Reason()`, `translateShutdownError`, `translateModifyError`, `ErrHyperVNamespaceMissing`.
- **Dependencies:** `wmiext.WmiError` and `wmiext` WBEM codes.
- **Integration role:** Converts low-level return codes into actionable Go errors across VM operations.
- **Risks/notes:** Typo in constant name `ErrShutdownStatusUnkown`; unknown codes collapse to generic messages, which may reduce diagnosability.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/ethernet_alloc_settings.go`
- **Purpose:** Models Ethernet connection allocation settings and helper functions for defaults/CIM conversion.
- **Key symbols/config:** `EthernetPortAllocationResourceType`, `EthernetPortAllocationSettings`, `fetchEthernetPortAllocationSettings`, `creatEthernetPortAllocationSettings`.
- **Dependencies:** `populateDefaults`, `createResourceSettingGeneric`.
- **Integration role:** Backing object used when connecting synthetic NIC to a virtual switch.
- **Risks/notes:** Function name typo `creatEthernetPortAllocationSettings`; large WMI-shaped struct likely brittle to schema changes.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/ethernet_port_settings.go`
- **Purpose:** Models synthetic NIC settings and creates switch connection resources.
- **Key symbols/config:** `SyntheticEthernetPortResourceType`, `DefaultSwitchId`, `DefineEthernetPortConnection`.
- **Dependencies:** WQL lookup of `Msvm_VirtualEthernetSwitch`, `wmiext.Service`, Ethernet allocation helpers, `addResource`.
- **Integration role:** Implements network attach step in builder flow (`AddEthernetPortAllocation("")` for default switch).
- **Risks/notes:** Raw WQL string interpolation with `switchName` (quoting/escaping sensitivity); default switch is hardcoded GUID and environment-dependent.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/kvp.go`
- **Purpose:** KVP data item construction, KVP XML parsing, and KVP error translation.
- **Key symbols/config:** KVP result code constants, `createKvpItem`, `parseKvpMapXml`, `translateKvpError`, `KvpError`.
- **Dependencies:** `wmiext.JobError`, XML decoder/unmarshal behavior.
- **Integration role:** Underpins VM guest-host metadata operations (`Add/Modify/Remove/GetKeyValuePair*` in `vm.go`).
- **Risks/notes:** XML parser assumes expected `PROPERTY` layout; unknown KVP error codes are passed through raw source error.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/memory_settings.go`
- **Purpose:** Represents VM memory resource settings and serializers/default fetchers.
- **Key symbols/config:** `MemoryResourceType`, `MemorySettings`, `fetchDefaultMemorySettings`, `createMemorySettings`.
- **Dependencies:** `populateDefaults`, `createResourceSettingGeneric`.
- **Integration role:** Used in VM definition and later updates (`UpdateProcessorMemSettings`).
- **Risks/notes:** Caller must manage consistency among memory fields (`Limit`, `VirtualQuantity`, dynamic-memory knobs).

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/network_settings_builder.go`
- **Purpose:** Fluent builder for adding synthetic NICs and switch allocations.
- **Key symbols/config:** `NetworkSettingsBuilder`, `SyntheticEthernetPortSettingsBuilder`, `EthernetPortAllocationSettingsBuilder`, `Complete()`.
- **Dependencies:** `SystemSettings.AddSyntheticEthernetPort`, `DefineEthernetPortConnection`.
- **Integration role:** Network counterpart to drive builder; used in VM creation when `config.Network` is true.
- **Risks/notes:** Same sticky error propagation pattern as drive builder; no explicit validation that allocation was created before finishing.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/processor_settings.go`
- **Purpose:** Represents CPU resource settings and helper conversion/default retrieval.
- **Key symbols/config:** `ProcessorResourceType`, `ProcessorSettings`, `fetchDefaultProcessorSettings`, `createProcessorSettings`.
- **Dependencies:** `populateDefaults`, `createResourceSettingGeneric`.
- **Integration role:** CPU configuration in initial VM definition and subsequent modify operations.
- **Risks/notes:** Many advanced CPU flags exposed directly; misuse can affect compatibility/perf across hosts.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/resources_settings.go`
- **Purpose:** Common resource base type + generic default lookup and CIM instance creation.
- **Key symbols/config:** `ResourceSettings`, `createResourceSettingGeneric`, `populateDefaults`, `findResourceDefaults`.
- **Dependencies:** WMI queries over `Msvm_AllocationCapabilities` and `Msvm_SettingsDefineCapabilities`.
- **Integration role:** Core plumbing reused by memory/processor/storage/network resource creation paths.
- **Risks/notes:** `createResourceSettingGeneric` does not `defer service.Close()` (potential resource leak); default lookup assumes `ValueRole == 0` exists.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/scsi_controller.go`
- **Purpose:** Adds synthetic disk/DVD drives to a SCSI controller.
- **Key symbols/config:** `ScsiControllerSettings`, `AddSyntheticDiskDrive`, `AddSyntheticDvdDrive`, `createSyntheticDriveInternal`.
- **Dependencies:** `populateDefaults`, `createResourceSettingGeneric`, `addResource`, WMI service.
- **Integration role:** Mid-layer between system settings and specific storage backing attachment.
- **Risks/notes:** Slot is formatted directly as decimal string without pre-validation; slot conflicts are delegated to Hyper-V errors.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/storage_alloc_settings.go`
- **Purpose:** Shared storage allocation struct for VHD and VDVD resource settings.
- **Key symbols/config:** `StorageAllocationSettings` with `setParent`, `setHostResource`, `Path`.
- **Dependencies:** Used through `diskAssociation` interface in disk resource creation.
- **Integration role:** Encapsulates host path binding and generic storage metadata for attached media.
- **Risks/notes:** Struct is broad; many fields are low-level and likely only partially relevant per subtype.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/summary.go`
- **Purpose:** Defines summary information request IDs and result data models.
- **Key symbols/config:** `SummaryRequest*` constants, `SummaryRequestCommon`, `SummaryRequestNearAll`, `SummaryInformation`, `ConcreteJob`.
- **Dependencies:** Consumed by VMM/VM summary query methods.
- **Integration role:** Typed interface for Hyper-V `GetSummaryInformation` API.
- **Risks/notes:** Duplicate numeric value `132` for `SummaryRequestIntegrationServicesVersionState2` and `SummaryRequestOtherEnabledState` may cause ambiguous intent.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/system_settings.go`
- **Purpose:** Represents VM system settings and provides resource attach helpers.
- **Key symbols/config:** `SystemSettings`, `DefaultSystemSettings`, `AddScsiController`, `AddSyntheticEthernetPort`, `createSystemResourceInternal`, `addResource`, `GetVM`.
- **Dependencies:** WMI `Msvm_VirtualSystemManagementService`, generic resource helpers, `waitVMResult`.
- **Integration role:** Root object around which controllers, drives, NICs are attached during VM provisioning.
- **Risks/notes:** Defaults hardcode policy choices (startup/shutdown/snapshot/protocol); add-resource path depends on asynchronous job handling correctness.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/system_settings_builder.go`
- **Purpose:** Builder for initial VM definition payload (system + processor + memory) and `DefineSystem` invocation.
- **Key symbols/config:** `SystemSettingsBuilder`, `Prepare*` methods, `Build()`.
- **Dependencies:** `fetchDefault*Settings`, `createMemorySettings`, `createProcessorSettings`, WMI `DefineSystem`.
- **Integration role:** First stage of VM creation, producing persisted `SystemSettings` used by drive/network builders.
- **Risks/notes:** In `Build()`, on prepare failure it returns `nil, err` where `err` may still be nil instead of `builder.err` (likely bug masking root cause).

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vdvd_storage_settings.go`
- **Purpose:** Type specialization for virtual DVD storage allocation settings.
- **Key symbols/config:** `VirtualDvdDiskType`, `VirtualDvdDiskStorageSettings`.
- **Dependencies:** Embeds `StorageAllocationSettings`; linked from DVD drive settings.
- **Integration role:** Concrete type passed through generic disk attach workflow for ISO media.
- **Risks/notes:** Behavior mostly inherited; no type-specific validation in this file.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vhd.go`
- **Purpose:** Runtime VHD utilities: resize disk and query current max internal size.
- **Key symbols/config:** `ResizeDisk`, `GetDiskSize`, WMI methods `ResizeVirtualHardDisk` and `GetVirtualHardDiskSettingData`.
- **Dependencies:** `wmiext`, `strongunits`, XML parsing of returned CIM text.
- **Integration role:** Post-provisioning disk lifecycle management utilities.
- **Risks/notes:** No build tag here unlike most package files (portability/build behavior worth verifying); `ResizeDisk` warns no guard against shrinking below valid size; XML parsing relies on expected `MaxInternalSize` property presence.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vhd_settings.go`
- **Purpose:** Data model for virtual hard disk setting data schema.
- **Key symbols/config:** `VirtualHardDiskSettings` fields (`Format`, `Type`, `MaxInternalSize`, `Path`, etc.).
- **Dependencies:** Used by VMM `CreateVhdxFile`.
- **Integration role:** Serialized into `Msvm_VirtualHardDiskSettingData` CIM payload.
- **Risks/notes:** Pure struct mapping; correctness depends on caller populating compatible Hyper-V values.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vhd_storage_settings.go`
- **Purpose:** Type specialization for virtual hard disk attachment settings.
- **Key symbols/config:** `VirtualHardDiskType`, `VirtualHardDiskStorageSettings`.
- **Dependencies:** Embeds `StorageAllocationSettings`; used by synthetic disk drive methods/builders.
- **Integration role:** Represents attached VHD resource state after add-resource operation.
- **Risks/notes:** No in-file validation; relies on shared disk attach path for correctness.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vm.go`
- **Purpose:** Core VM operations: start/stop/remove, KVP CRUD, summary/config retrieval, and creation orchestration via builders.
- **Key symbols/config:** `VirtualMachine`, `waitVMResult`, lifecycle methods, `GetSummaryInformation`, `NewVirtualMachine`, `UpdateProcessorMemSettings`.
- **Dependencies:** `wmiext`, KVP helpers, system/drive/network builders, summary models, filesystem (`os.Remove`, `os.Stat`).
- **Integration role:** Main high-level API surface consumed by callers for VM management.
- **Risks/notes:** `Stop` polling loop is fixed-count/time and may race slow shutdown; `NewVirtualMachine` has limited rollback if mid-creation step fails; `Remove(diskPath)` deletes host file directly if provided.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vm_config.go`
- **Purpose:** Defines VM state enums and user-facing config/status structs.
- **Key symbols/config:** `vmState` constants, `EnabledState` + `String/equal`, `HyperVConfig`, `HardwareConfig`, `Statuses`.
- **Dependencies:** Used across VM lifecycle/config APIs.
- **Integration role:** Contract between callers and VM creation/status methods.
- **Risks/notes:** `EnabledState.String()` defaults to `"starting"` for unknown values, potentially misleading for unexpected states.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/libhvee/pkg/hypervctl/vmm.go`
- **Purpose:** Manager-level Hyper-V operations: service creation, VM discovery, VHD creation, summary retrieval.
- **Key symbols/config:** `VirtualMachineManager`, `NewLocalHyperVService`, `GetAll`, `GetMachine`, `Exists`, `CreateVhdxFile`, `GetSummaryInformation`.
- **Dependencies:** `wmiext` service/query APIs, `waitVMResult`, error translation in `NewLocalHyperVService`.
- **Integration role:** Entry point for host-scoped operations; creates `VirtualMachine` objects bound to manager.
- **Risks/notes:** `getMachine` allocates an enum it never uses (`ExecQuery` + `FindFirstInstance` redundancy); name lookup uses direct string formatting in WQL and may be sensitive to quoting/escaping in VM names.



