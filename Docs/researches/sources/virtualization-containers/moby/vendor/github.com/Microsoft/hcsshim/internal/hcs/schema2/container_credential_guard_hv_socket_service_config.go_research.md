# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_hv_socket_service_config.go

Source group: `group-032909-7ed30bffd404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/attachment.go`
- Purpose: Describes one storage attachment (typically virtual disk/media) on a controller.
- Important symbols/configuration: `Attachment` fields include `Type_`, `Path`, caching/flush flags, read-only, sparse/compression and VHD-related toggles.
- Dependencies: No imports; pure schema DTO.
- Integration role: Used under SCSI maps to encode disk attach semantics for VM/container storage.
- Risks: Many booleans are low-level and host-version sensitive; invalid combinations can fail attach or hurt durability/perf.
- Study notes: Validate which flags are honored per Windows build and media type.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/battery.go`
- Purpose: Marker config for exposing a virtual battery device.
- Important symbols/configuration: Empty `Battery` struct.
- Dependencies: None.
- Integration role: Presence in `Devices.Battery` likely means “enable/default battery behavior”.
- Risks: Empty marker types rely on presence/absence only; easy to misread as unused.
- Study notes: Trace usage sites to confirm whether non-nil pointer triggers device creation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cache_query_stats_response.go`
- Purpose: Carries cache-related performance stats.
- Important symbols/configuration: `L3OccupancyBytes`, `L3TotalBwBytes`, `L3LocalBwBytes`.
- Dependencies: None.
- Integration role: Returned from query APIs for host/cache telemetry.
- Risks: `int32` may overflow for large counters.
- Study notes: Confirm units/window semantics at producer side.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/chipset.go`
- Purpose: VM chipset/firmware configuration.
- Important symbols/configuration: `Uefi`, serial/asset tags, `UseUtc`, optional `LinuxKernelDirect`, `FirmwareFile`.
- Dependencies: `Uefi`, `LinuxKernelDirect`, `FirmwareFile` sibling schema types.
- Integration role: Nested under `VirtualMachine`.
- Risks: Feature comments indicate build-gated fields; unsupported hosts may reject.
- Study notes: Map which fields apply only to UEFI/LCOW scenarios.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cimfs.go`
- Purpose: Defines a CIMFS mount descriptor.
- Important symbols/configuration: `CimMount` with `ImagePath`, `FileSystemName`, `VolumeGuid`, `MountFlags`.
- Dependencies: None.
- Integration role: Newer (2.5) filesystem mounting path.
- Risks: Flags/FS name correctness critical; weak validation at DTO level.
- Study notes: Identify where this object is serialized into guest mount requests.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/close_handle.go`
- Purpose: Process-modification payload for closing stdio handles.
- Important symbols/configuration: `CloseHandle.Handle` typed as `guestrequest.STDIOHandle` (manual fix from generated string).
- Dependencies: `internal/protocol/guestrequest`.
- Integration role: Used inside `ProcessModifyRequest`.
- Risks: Manual generator deviation must stay aligned with protocol enum values.
- Study notes: Confirm JSON representation expected by GCS for this typed handle.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/com_port.go`
- Purpose: Configures a virtual COM port endpoint.
- Important symbols/configuration: `NamedPipe`, `OptimizeForDebugger`.
- Dependencies: None.
- Integration role: Values in `Devices.ComPorts` map.
- Risks: Empty string means disconnected by convention; debugger flag may alter timing/behavior.
- Study notes: Check COM port key naming conventions (`0`,`1`, etc.) in callers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/compute_system.go`
- Purpose: Top-level HCS compute-system creation schema.
- Important symbols/configuration: Owner/version/hosting IDs plus either `Container` or `VirtualMachine`.
- Dependencies: `Version`, `Container`, `VirtualMachine`.
- Integration role: Root request body for create operations.
- Risks: `HostedSystem interface{}` and mixed modality (container vs VM) can cause ambiguous payloads.
- Study notes: Verify exclusivity rules between `Container`, `VirtualMachine`, and `HostedSystem`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/configuration.go`
- Purpose: Swagger client configuration/auth context helpers.
- Important symbols/configuration: context keys (`ContextOAuth2`, `ContextBasicAuth`, etc.), `Configuration`, `NewConfiguration`.
- Dependencies: `net/http`.
- Integration role: Supports generated API client plumbing; less central for direct hcsshim internal calls.
- Risks: String context keys are easier to collide than unexported struct keys.
- Study notes: Distinguish this client config from runtime VM/container config schemas.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/console_size.go`
- Purpose: Canonical console resize payload.
- Important symbols/configuration: `ConsoleSize{Height, Width uint16}` with local type fix.
- Dependencies: None.
- Integration role: Used in `ProcessModifyRequest`.
- Risks: Type mismatch with older generated/int32 fields elsewhere can cause conversion bugs.
- Study notes: Reconcile with `ProcessParameters.ConsoleSize []int32` legacy shape.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container.go`
- Purpose: Container-specific create settings.
- Important symbols/configuration: Guest OS, storage, mounts/pipes, memory/cpu, networking, hvsocket, credential guard, registry, assigned devices.
- Dependencies: Many sibling schema types.
- Integration role: `ComputeSystem.Container` or `HostedSystem.Container`.
- Risks: Large optional graph; partial invalid configs are easy.
- Study notes: Track which fields are Windows-only vs LCOW-only.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_add_instance_request.go`
- Purpose: Payload to add a credential guard instance.
- Important symbols/configuration: `Id`, `CredentialSpec`, `Transport`.
- Dependencies: None.
- Integration role: Used via `ContainerCredentialGuardOperationRequest.OperationDetails`.
- Risks: Unvalidated free-form `Transport` and credential spec format.
- Study notes: Pair with operation enum and remove request types.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_hv_socket_service_config.go`
- Purpose: Binds a CCG service ID to HV socket service config.
- Important symbols/configuration: `ServiceId`, `ServiceConfig`.
- Dependencies: `HvSocketServiceConfig`.
- Integration role: Part of per-instance credential guard connection setup.
- Risks: Misconfigured SDDL may block auth path.
- Study notes: Audit default-vs-explicit service security descriptors.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_instance.go`
- Purpose: Represents one active/configured CCG instance.
- Important symbols/configuration: `Id`, `CredentialGuard`, `HvSocketConfig`.
- Dependencies: `ContainerCredentialGuardState`, `ContainerCredentialGuardHvSocketServiceConfig`.
- Integration role: Returned/managed in system info.
- Risks: Multiple instance state reconciliation complexity.
- Study notes: Verify uniqueness and lifecycle semantics for `Id`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_modify_operation.go`
- Purpose: Enum of CCG mutation operations.
- Important symbols/configuration: `AddInstance`, `RemoveInstance`.
- Dependencies: None.
- Integration role: Drives interpretation of operation detail payload.
- Risks: Stringly typed operations.
- Study notes: Ensure callers switch payload type by operation value.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_operation_request.go`
- Purpose: Wrapper for CCG modify calls.
- Important symbols/configuration: `Operation`, `OperationDetails interface{}`.
- Dependencies: `ContainerCredentialGuardModifyOperation`.
- Integration role: Generic request envelope.
- Risks: `interface{}` allows runtime type mismatch.
- Study notes: Central place for strict validation before marshal.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_remove_instance_request.go`
- Purpose: Payload to remove a CCG instance.
- Important symbols/configuration: `Id`.
- Dependencies: None.
- Integration role: Operation details for `RemoveInstance`.
- Risks: Missing/unknown IDs produce opaque host errors.
- Study notes: Confirm whether ID is required or optional default instance behavior exists.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_state.go`
- Purpose: Stores effective CCG connection/auth state.
- Important symbols/configuration: `Cookie`, `RpcEndpoint`, `Transport`, `CredentialSpec`.
- Dependencies: None.
- Integration role: Embedded both in container config and instance info.
- Risks: Sensitive fields (cookie/spec) can leak via logs.
- Study notes: Verify redaction strategy in upstream logging paths.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_system_info.go`
- Purpose: Query response aggregating CCG instances.
- Important symbols/configuration: `Instances []ContainerCredentialGuardInstance`.
- Dependencies: `ContainerCredentialGuardInstance`.
- Integration role: Service/system property query output.
- Risks: Stale snapshots during concurrent modify operations.
- Study notes: Check whether ordering has meaning.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_memory_information.go`
- Purpose: Container memory usage view from inside container.
- Important symbols/configuration: totals, usage, committed/shared, limits/peak as `int32`.
- Dependencies: None.
- Integration role: Part of property/statistics responses.
- Risks: `int32` range too small for modern memory sizes.
- Study notes: Confirm if values are MB/pages rather than bytes despite field names.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cpu_group.go`
- Purpose: CPU group reference for resource partitioning.
- Important symbols/configuration: `CpuGroup.Id`.
- Dependencies: None.
- Integration role: Used in VM processor config and management operations.
- Risks: Invalid/nonexistent ID linkage.
- Study notes: Track mapping to hypervisor group IDs.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cpu_group_affinity.go`
- Purpose: CPU affinity assignment model for a group.
- Important symbols/configuration: count and explicit logical processor list.
- Dependencies: None.
- Integration role: Included in `CpuGroupConfig`.
- Risks: Count/list inconsistency.
- Study notes: Validate topology-aware constraints before submit.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cpu_group_config.go`
- Purpose: Full CPU group config object.
- Important symbols/configuration: `GroupId`, `Affinity`, property list, `HypervisorGroupId`.
- Dependencies: `CpuGroupAffinity`, `CpuGroupProperty`.
- Integration role: Returned by service property queries.
- Risks: Property codes are numeric and easy to misuse.
- Study notes: Distinguish client-visible `GroupId` from hypervisor numeric ID.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cpu_group_configurations.go`
- Purpose: Container for multiple CPU group configs.
- Important symbols/configuration: `CpuGroups []CpuGroupConfig`.
- Dependencies: `CpuGroupConfig`.
- Integration role: Service query response shape.
- Risks: None beyond list staleness.
- Study notes: Good boundary type for unmarshalling batched group data.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cpu_group_operations.go`
- Purpose: Enum for host CPU group operations.
- Important symbols/configuration: `CreateGroup`, `DeleteGroup`, `SetProperty`.
- Dependencies: None.
- Integration role: Used by `HostProcessorModificationRequest`.
- Risks: String ops require strict spelling.
- Study notes: Confirm operation/details type matrix.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/cpu_group_property.go`
- Purpose: CPU group property codes and key/value struct.
- Important symbols/configuration: `CPUGroupPropertyCode` constants and `CpuGroupProperty`.
- Dependencies: None.
- Integration role: Used in set-property workflows.
- Risks: Numeric codes reduce readability; no strong typing in struct (`uint32` not enum).
- Study notes: Wrap in helper APIs for safer property construction.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/create_group_operation.go`
- Purpose: Details payload for create CPU group operation.
- Important symbols/configuration: target `GroupId`, LP count, LP list.
- Dependencies: None.
- Integration role: `OperationDetails` when operation is `CreateGroup`.
- Risks: Count/list mismatch and invalid LP indexes.
- Study notes: Prevalidate against `ProcessorTopology`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/debug_options.go`
- Purpose: VM crash/debug dump file path settings.
- Important symbols/configuration: bugcheck/triple-fault/firmware dump paths.
- Dependencies: None.
- Integration role: `VirtualMachine.DebugOptions`.
- Risks: Path accessibility/permissions and potential sensitive dump exposure.
- Study notes: Clarify host path resolution context and cleanup policy.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/delete_group_operation.go`
- Purpose: Details payload for delete CPU group operation.
- Important symbols/configuration: `GroupId`.
- Dependencies: None.
- Integration role: `OperationDetails` when deleting group.
- Risks: Deleting in-use group may fail or disrupt scheduling.
- Study notes: Determine precondition checks available.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/device.go`
- Purpose: Container device assignment descriptor.
- Important symbols/configuration: `DeviceType` enum and fields for class GUID/location path.
- Dependencies: None.
- Integration role: `Container.AssignedDevices`.
- Risks: Field relevance depends on `Type`; invalid combos likely runtime errors.
- Study notes: Add validation matrix per `DeviceType`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/devices.go`
- Purpose: VM device set configuration aggregate.
- Important symbols/configuration: maps/pointers for COM, SCSI, PMem, NICs, input/video, HV socket, file shares, battery, IOV, shared memory, virtual PCI.
- Dependencies: Many sibling device types.
- Integration role: `VirtualMachine.Devices`.
- Risks: Mixed JSON tag styles; `VirtualPci` tag lacks field name (`json:",omitempty"`), relying on default key.
- Study notes: High-value file for capability coverage and version-gating.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/enhanced_mode_video.go`
- Purpose: Enhanced mode video config wrapper.
- Important symbols/configuration: `ConnectionOptions *RdpConnectionOptions`.
- Dependencies: `RdpConnectionOptions`.
- Integration role: Optional `Devices.EnhancedModeVideo`.
- Risks: Access SID/pipe misconfig may block sessions.
- Study notes: Compare with `VideoMonitor.ConnectionOptions` overlap.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/firmware.go`
- Purpose: Experimental firmware-file parameter blob.
- Important symbols/configuration: `FirmwareFile.Parameters []byte` with explicit instability warning.
- Dependencies: None.
- Integration role: Optional `Chipset.FirmwareFile`.
- Risks: Pre-release field can change semantics; hard dependencies are brittle.
- Study notes: Treat as feature-flagged and host-build-guarded.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/flexible_io_device.go`
- Purpose: Flexible I/O device descriptor.
- Important symbols/configuration: emulator ID, hosting model, string configuration list.
- Dependencies: None.
- Integration role: Values in `Devices.FlexibleIov`.
- Risks: Opaque string config schema; poor compile-time safety.
- Study notes: Locate concrete examples/tests for valid `Configuration` payloads.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/guest_connection.go`
- Purpose: Guest service transport behavior toggles.
- Important symbols/configuration: `UseVsock`, `UseConnectedSuspend`.
- Dependencies: None.
- Integration role: `VirtualMachine.GuestConnection`.
- Risks: Transport mismatch with guest capabilities.
- Study notes: Pair with queried `GuestConnectionInfo`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/guest_connection_info.go`
- Purpose: Reported guest communication capabilities.
- Important symbols/configuration: supported schema versions, protocol version, guest-defined caps.
- Dependencies: `Version`.
- Integration role: Returned in `Properties`.
- Risks: `*interface{}` for capabilities is awkward and untyped.
- Study notes: Normalize capability payloads at API boundary.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/guest_crash_reporting.go`
- Purpose: Guest crash reporting wrapper.
- Important symbols/configuration: `WindowsCrashSettings`.
- Dependencies: `WindowsCrashReporting`.
- Integration role: `Devices.GuestCrashReporting`.
- Risks: Windows-centric; irrelevant/unsupported in Linux guests.
- Study notes: Confirm routing of generated dumps to host paths.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/guest_os.go`
- Purpose: Basic guest OS identity settings.
- Important symbols/configuration: `HostName`.
- Dependencies: None.
- Integration role: `Container.GuestOs`.
- Risks: Hostname constraints/normalization not encoded.
- Study notes: Check whether this maps to Windows computer name or Linux hostname semantics.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/guest_state.go`
- Purpose: Persistent/transient guest/runtime state file settings.
- Important symbols/configuration: state file paths/types and `ForceTransientState`.
- Dependencies: None.
- Integration role: `VirtualMachine.GuestState`.
- Risks: Path mistakes can corrupt state lifecycles; file-type mismatch by isolation mode.
- Study notes: Understand clone/template interactions with transient override.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/host_processor_modify_request.go`
- Purpose: Host service request envelope for CPU group processor modifications.
- Important symbols/configuration: `Operation`, `OperationDetails interface{}`.
- Dependencies: `CPUGroupOperation`.
- Integration role: Sent to service-level processor modify APIs.
- Risks: Untyped details payload.
- Study notes: Implement operation-specific constructors for safety.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/hosted_system.go`
- Purpose: Nested/hosted system definition (container-centric).
- Important symbols/configuration: `SchemaVersion`, `Container`.
- Dependencies: `Version`, `Container`.
- Integration role: Used with hosting compute-system scenarios.
- Risks: Potential overlap/confusion with `ComputeSystem.HostedSystem interface{}`.
- Study notes: Trace actual use to understand why both forms exist.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/hv_socket.go`
- Purpose: Container/VM HV socket settings with PowerShell Direct flag.
- Important symbols/configuration: `Config`, `EnablePowerShellDirect`.
- Dependencies: `HvSocketSystemConfig`.
- Integration role: `Container.HvSocket`.
- Risks: PowerShell Direct exposure implications.
- Study notes: Compare with `HvSocket2` usage in VM devices.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/hv_socket_2.go`
- Purpose: VM device-oriented HV socket wrapper.
- Important symbols/configuration: `HvSocketConfig`.
- Dependencies: `HvSocketSystemConfig`.
- Integration role: `Devices.HvSocket`.
- Risks: Naming overlap with `HvSocket` can cause misuse.
- Study notes: Keep container vs VM schema paths distinct in callers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/hv_socket_address.go`
- Purpose: Startup/restore HV socket address mapping.
- Important symbols/configuration: `LocalAddress`, `ParentAddress`.
- Dependencies: None.
- Integration role: Applied by GCS on lifecycle transitions.
- Risks: Invalid address format.
- Study notes: Clarify whether addresses are GUIDs vs other string forms.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/hv_socket_service_config.go`
- Purpose: Per-service HV socket ACL and behavior config.
- Important symbols/configuration: bind/connect SDDL, wildcard binds, `Disabled`.
- Dependencies: None.
- Integration role: Values in `HvSocketSystemConfig.ServiceTable`.
- Risks: Security descriptor misconfig can overexpose guest services.
- Study notes: Audit secure defaults when descriptors omitted.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/hv_socket_system_config.go`
- Purpose: System-level HV socket default security and service table.
- Important symbols/configuration: default bind/connect descriptors, `ServiceTable`.
- Dependencies: `HvSocketServiceConfig`.
- Integration role: Shared core for both container and VM socket configs.
- Risks: Weak defaults impact all unlisted services.
- Study notes: Prioritize review for least-privilege posture.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/interrupt_moderation_mode.go`
- Purpose: Defines names/values for IOV interrupt moderation modes.
- Important symbols/configuration: name/value enums and `InterruptModerationValueToName` map.
- Dependencies: None.
- Integration role: Referenced by NIC `IovSettings`.
- Risks: One-way map only (value→name); caller conversions may diverge.
- Study notes: Add inverse lookup helper if needed.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/iov_settings.go`
- Purpose: NIC SR-IOV offload tuning settings.
- Important symbols/configuration: optional offload weight, queue pairs, moderation mode.
- Dependencies: `InterruptModerationName`.
- Integration role: `NetworkAdapter.IovSettings`.
- Risks: Pointer fields distinguish unset vs zero; misuse can unintentionally disable offload.
- Study notes: Document explicit defaulting behavior.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/isolation_settings.go`
- Purpose: VM isolation/trust/debug configuration.
- Important symbols/configuration: `IsolationType`, debug host/port, launch data, optional `HclEnabled`.
- Dependencies: None.
- Integration role: Nested in `SecuritySettings`.
- Risks: Debug fields may expose sensitive host interfaces.
- Study notes: Treat debug values as privileged config; gate in production.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/keyboard.go`
- Purpose: Marker for virtual keyboard device.
- Important symbols/configuration: Empty `Keyboard`.
- Dependencies: None.
- Integration role: `Devices.Keyboard` presence toggle.
- Risks: Presence-only semantics.
- Study notes: Verify if this is for interactive VM sessions only.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/layer.go`
- Purpose: Container filesystem layer descriptor.
- Important symbols/configuration: `FileSystemFilterType` constants, `Layer` ID/path/path type/cache mode.
- Dependencies: None.
- Integration role: `Storage.Layers`.
- Risks: `Cache` is free-form string with comment-based default behavior.
- Study notes: Map valid `PathType`/`Cache` values from platform docs.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/linux_kernel_direct.go`
- Purpose: Direct Linux kernel boot parameters.
- Important symbols/configuration: kernel/initrd paths and cmdline.
- Dependencies: None.
- Integration role: Optional `Chipset.LinuxKernelDirect`.
- Risks: Wrong cmdline/paths break boot; version-gated feature.
- Study notes: Validate host build support before setting.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/logical_processor.go`
- Purpose: Describes host logical processor topology entry.
- Important symbols/configuration: LP index, NUMA node, package/core, root VP index.
- Dependencies: None.
- Integration role: Included in `ProcessorTopology`.
- Risks: Mixed signed/unsigned fields can complicate comparisons.
- Study notes: Use for CPU pinning and group affinity validation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/mapped_directory.go`
- Purpose: Host directory bind mount into container.
- Important symbols/configuration: host path/type, container path, read-only.
- Dependencies: None.
- Integration role: `Container.MappedDirectories`.
- Risks: Path-type mismatches and overbroad writable mounts.
- Study notes: Security review should focus on writable host paths.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/mapped_pipe.go`
- Purpose: Named-pipe mapping between host and container.
- Important symbols/configuration: container pipe name, host path/type.
- Dependencies: None.
- Integration role: `Container.MappedPipes`.
- Risks: Pipe ACL and namespace exposure risks.
- Study notes: Confirm expected pipe path format on Windows host.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/memory.go`
- Purpose: Simple container memory limit config.
- Important symbols/configuration: `SizeInMB`.
- Dependencies: None.
- Integration role: `Container.Memory`.
- Risks: No guardrails for min/max values.
- Study notes: Determine whether zero means default/unlimited.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/memory_backing_type.go`
- Purpose: Enum for VM memory backing policy.
- Important symbols/configuration: `Physical`, `Virtual`, `Hybrid`.
- Dependencies: None.
- Integration role: `VirtualMachineMemory.Backing`.
- Risks: Behavior may differ significantly across hosts.
- Study notes: Tie enum usage to overcommit and NUMA settings.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/memory_information_for_vm.go`
- Purpose: VM memory info query payload.
- Important symbols/configuration: node count, aggregate `VmMemory`, per-node infos.
- Dependencies: `VmMemory`, `VirtualNodeInfo`.
- Integration role: `Properties.Memory`.
- Risks: Snapshot consistency across aggregate and per-node fields.
- Study notes: Useful for runtime diagnostics and balancing analysis.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/memory_stats.go`
- Purpose: Runtime memory stats summary.
- Important symbols/configuration: commit usage/peak and private working set bytes.
- Dependencies: None.
- Integration role: `Statistics.Memory`.
- Risks: Counter reset semantics not encoded.
- Study notes: Compare with cgroup metrics for LCOW differences.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_container_definition_device.go`
- Purpose: Device namespace extension container for container definitions.
- Important symbols/configuration: `DeviceExtension []DeviceExtension`.
- Dependencies: `DeviceExtension`.
- Integration role: `Container.AdditionalDeviceNamespace`.
- Risks: JSON key uses snake case unlike most schema (`device_extension`).
- Study notes: Mixed naming likely from separate model generator; watch compatibility.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_device_category.go`
- Purpose: Groups interface classes under a device category.
- Important symbols/configuration: category `Name`, `InterfaceClass` list.
- Dependencies: `InterfaceClass`.
- Integration role: Device namespace modeling.
- Risks: Free-form names; no enum constraints.
- Study notes: Understand expected category names from host API docs.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_device_extension.go`
- Purpose: Couples device category with namespace extension data.
- Important symbols/configuration: `DeviceCategory`, `Namespace`.
- Dependencies: `DeviceCategory`, `DeviceExtensionNamespace`.
- Integration role: Part of advanced device namespace injection.
- Risks: Deep optional pointers can produce partially valid objects.
- Study notes: Validate before marshal to reduce opaque host errors.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_device_instance.go`
- Purpose: Concrete device instance descriptor.
- Important symbols/configuration: ID, location path, port name, interface classes.
- Dependencies: `InterfaceClass`.
- Integration role: `DeviceNamespace.DeviceInstance`.
- Risks: Host-specific location path formats.
- Study notes: Map against PnP device identifiers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_device_namespace.go`
- Purpose: Namespace-level device requirements and included instances/categories.
- Important symbols/configuration: `RequiresDriverstore`, category and instance arrays.
- Dependencies: `DeviceCategory`, `DeviceInstance`.
- Integration role: Under `DeviceExtensionNamespace.Device`.
- Risks: Driverstore requirement can break launch if unmet.
- Study notes: Clarify interaction with assigned devices and driver staging.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_interface_class.go`
- Purpose: Interface-class selector schema.
- Important symbols/configuration: `Type_`, `Identifier`, `Recurse`.
- Dependencies: None.
- Integration role: Used in device category/instance matching.
- Risks: Ambiguous `Type_` meanings without external docs.
- Study notes: Collect real payload examples for type identifiers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_namespace.go`
- Purpose: Root namespace extension containing object and device namespaces.
- Important symbols/configuration: `Ob`, `Device`.
- Dependencies: `ObjectNamespace`, `DeviceNamespace`.
- Integration role: Embedded via `DeviceExtension`.
- Risks: Complex graph may be under-tested in mainstream paths.
- Study notes: Verify serialization shape with host contract tests.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_object_directory.go`
- Purpose: Recursive object-directory namespace definition.
- Important symbols/configuration: name/clone/shadow plus symlink/subdirectory lists.
- Dependencies: `ObjectSymlink`, self-recursive `ObjectDirectory`.
- Integration role: Under object namespace extension.
- Risks: Recursive structures can create deep/invalid trees.
- Study notes: Add cycle/depth checks in builder code.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_object_namespace.go`
- Purpose: Top-level object namespace entries.
- Important symbols/configuration: `Shadow`, `Symlink`, `Objdir`.
- Dependencies: `ObjectSymlink`, `ObjectDirectory`.
- Integration role: `DeviceExtensionNamespace.Ob`.
- Risks: Naming/permission semantics are opaque at schema layer.
- Study notes: Requires host object manager knowledge for safe use.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/model_object_symlink.go`
- Purpose: Object namespace symbolic link definition.
- Important symbols/configuration: link name/path/scope/clone path/access mask.
- Dependencies: None.
- Integration role: Part of object namespace structure.
- Risks: Access mask mistakes can overgrant namespace access.
- Study notes: Validate mask constants before production use.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/modification_request.go`
- Purpose: Generic property modification request.
- Important symbols/configuration: `PropertyType`, `Settings interface{}`.
- Dependencies: `PropertyType`.
- Integration role: Common wrapper for modify operations.
- Risks: Untyped settings per property type.
- Study notes: Strong candidate for typed helper constructors.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/modify_setting_request.go`
- Purpose: Lower-level modify settings request with optional guest subrequest.
- Important symbols/configuration: `ResourcePath`, typed `RequestType`, `Settings`, `GuestRequest`; manual generator fixes noted.
- Dependencies: `guestrequest.RequestType`.
- Integration role: Used for host or guest setting mutations.
- Risks: Double-`interface{}` payloads and path string fragility.
- Study notes: Track valid `ResourcePath` constants centrally.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/mouse.go`
- Purpose: Marker for virtual mouse device.
- Important symbols/configuration: Empty `Mouse`.
- Dependencies: None.
- Integration role: `Devices.Mouse` presence toggle.
- Risks: Presence-only semantics.
- Study notes: Usually relevant for interactive/GUI VM profiles.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/network_adapter.go`
- Purpose: Network adapter config.
- Important symbols/configuration: endpoint ID, MAC, optional IOV settings.
- Dependencies: `IovSettings`.
- Integration role: Values in `Devices.NetworkAdapters`.
- Risks: Endpoint and namespace wiring errors cause guest connectivity failures.
- Study notes: Ensure MAC normalization and endpoint existence checks.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/networking.go`
- Purpose: Container networking preferences and adapter attachment list.
- Important symbols/configuration: DNS behavior/search list, shared container name, namespace, adapter IDs.
- Dependencies: None.
- Integration role: `Container.Networking`.
- Risks: DNS and namespace strings are platform-sensitive.
- Study notes: Clarify adapter ID relationship to HNS endpoints.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/numa.go`
- Purpose: VM NUMA topology preference/config.
- Important symbols/configuration: virtual node count, preferred physical nodes, per-node settings, max size per node.
- Dependencies: `NumaSetting`.
- Integration role: `Topology.Numa`.
- Risks: Invalid topology requests may be rejected or degrade performance.
- Study notes: Cross-check with `VirtualMachineMemory` and processor NUMA settings.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/numa_node.go`
- Purpose: Maps virtual node to physical node.
- Important symbols/configuration: `VirtualNodeIndex`, `PhysicalNodeIndex`.
- Dependencies: None.
- Integration role: Supporting topology/query model.
- Risks: Mapping stale if host topology changes.
- Study notes: Useful in diagnostics rather than create path.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/numa_node_memory.go`
- Purpose: Memory capacity/availability on physical NUMA node.
- Important symbols/configuration: total/available pages.
- Dependencies: None.
- Integration role: Host resource telemetry.
- Risks: Page-unit interpretation required for human-readable reports.
- Study notes: Convert with system page size when presenting.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/numa_node_processor.go`
- Purpose: Processor assignment/availability on NUMA node.
- Important symbols/configuration: assigned and available processor counts.
- Dependencies: None.
- Integration role: Scheduling/capacity reporting.
- Risks: Snapshot races during dynamic allocations.
- Study notes: Pair with memory node stats for capacity planning.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/numa_processors.go`
- Purpose: NUMA processor distribution constraints.
- Important symbols/configuration: `CountPerNode Range`, `NodePerSocket`.
- Dependencies: inner `Range` type.
- Integration role: `VirtualMachineProcessor.NumaProcessorsSettings`.
- Risks: `Range` defines only `Max`; min semantics absent.
- Study notes: Understand host default min behavior.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/numa_setting.go`
- Purpose: Per-virtual-node NUMA assignment details.
- Important symbols/configuration: virtual/physical/socket IDs, processor and memory block counts, backing type.
- Dependencies: `MemoryBackingType`.
- Integration role: Element in `Numa.Settings`.
- Risks: Complex coupling across CPU/memory/socket values.
- Study notes: Needs topology solver/validator in higher-level code.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/pause_notification.go`
- Purpose: Guest-visible pause reason payload.
- Important symbols/configuration: `Reason`.
- Dependencies: None.
- Integration role: Nested in `PauseOptions`.
- Risks: Free-form reason text only.
- Study notes: Standardize reason values if consumers parse them.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/pause_options.go`
- Purpose: Pause API options.
- Important symbols/configuration: suspension level and hosted notification.
- Dependencies: `PauseNotification`.
- Integration role: Input to pause operations.
- Risks: Suspension level string is untyped.
- Study notes: Define constants in caller packages to avoid typos.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/plan9.go`
- Purpose: Plan9 filesystem share configuration.
- Important symbols/configuration: `Shares []Plan9Share`.
- Dependencies: `Plan9Share`.
- Integration role: `Devices.Plan9`.
- Risks: Plan9 usage niche; compatibility varies by guest.
- Study notes: Contrast with `VirtualSmb` for Windows guests.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/plan9_share.go`
- Purpose: One Plan9 share definition.
- Important symbols/configuration: naming/access/path/port, flags, RO, identity, allow-list.
- Dependencies: None.
- Integration role: Plan9 share entries.
- Risks: Flags are “private” bitfield; easy to misuse.
- Study notes: Prefer explicit booleans where available over raw `Flags`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/process_details.go`
- Purpose: Runtime process info in container.
- Important symbols/configuration: PID/image/time and CPU/memory counters.
- Dependencies: `time`.
- Integration role: `Properties.ProcessList`.
- Risks: Several counters as `int32` can overflow.
- Study notes: Clarify timestamp timezone/clock source assumptions.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/process_modify_request.go`
- Purpose: Process-level modify request.
- Important symbols/configuration: operation enum from guestrequest plus optional console resize or close-handle payloads.
- Dependencies: `guestrequest.ProcessModifyOperation`, `ConsoleSize`, `CloseHandle`.
- Integration role: Used by `HcsRpc_ModifyProcess`.
- Risks: Operation-specific required fields not enforced by type system.
- Study notes: Add request builders per operation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/process_parameters.go`
- Purpose: Process creation parameters inside container/guest.
- Important symbols/configuration: app/command/user/env, stdio pipe flags, console mode/size, login/session toggles.
- Dependencies: None.
- Integration role: Start-process API payload.
- Risks: Both `CommandLine` and `CommandArgs` may conflict; legacy console flags are platform-specific.
- Study notes: Define precedence rules clearly in callers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/process_status.go`
- Purpose: Process status/wait result payload.
- Important symbols/configuration: PID/exited/exit code/last wait, with local type fixes to unsigned widths.
- Dependencies: None.
- Integration role: Returned by process management APIs.
- Risks: Type divergence from autogenerated schema must stay consistent across marshaling.
- Study notes: Verify zero values semantics when process not exited.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/processor.go`
- Purpose: Container CPU allocation settings.
- Important symbols/configuration: `Count`, `Maximum`, `Weight`.
- Dependencies: None.
- Integration role: `Container.Processor`.
- Risks: Unit semantics for `Maximum`/`Weight` depend on HCS contract.
- Study notes: Pair with docs for valid ranges.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/processor_stats.go`
- Purpose: CPU runtime usage counters.
- Important symbols/configuration: total/user/kernel runtime in 100ns units.
- Dependencies: None.
- Integration role: `Statistics.Processor`.
- Risks: Requires unit conversion for user-facing telemetry.
- Study notes: Good for per-container CPU accounting.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/processor_topology.go`
- Purpose: Host logical processor topology response.
- Important symbols/configuration: total count and detailed `LogicalProcessors`.
- Dependencies: `LogicalProcessor`.
- Integration role: Queried via property `PTProcessorTopology`.
- Risks: Large arrays for high-core hosts.
- Study notes: Basis for CPU group affinity tooling.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/properties.go`
- Purpose: Main property query response object for compute systems.
- Important symbols/configuration: identity/state, memory/statistics/processes, shared memory info, guest connection, LCOW cgroup metrics.
- Dependencies: many sibling types plus `containerd/cgroups v3` metrics.
- Integration role: Central read-model for inspect/query operations.
- Risks: Hybrid source fields (HCS + LCOW-only) may be nil/missing unpredictably.
- Study notes: High-priority schema for consumers; add robust nil-handling.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/property_query.go`
- Purpose: Selective property query request.
- Important symbols/configuration: `PropertyTypes []PropertyType`.
- Dependencies: `PropertyType`.
- Integration role: Input controlling response payload size/content.
- Risks: Unsupported property types may fail or be ignored by host version.
- Study notes: Prefer explicit minimal query sets for performance.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/property_type.go`
- Purpose: Enum of queryable/modifiable property domains.
- Important symbols/configuration: memory/stats/process/shared memory/CCG/guest connection/topology/cpu group/system GUID.
- Dependencies: None.
- Integration role: Used across query and modification wrappers.
- Risks: Contains manually added value (`PTContainerCredentialGuard`) that may diverge from generated upstream.
- Study notes: Keep enum synced with host schema evolution.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/rdp_connection_options.go`
- Purpose: RDP channel access controls.
- Important symbols/configuration: allowed SIDs and named pipe endpoint.
- Dependencies: None.
- Integration role: Used by video-related device configs.
- Risks: SID misconfig causes access failures or overexposure.
- Study notes: Confirm pipe naming and ACL requirements.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/registry_changes.go`
- Purpose: Registry mutation batch for guest/VM.
- Important symbols/configuration: add values and delete keys lists.
- Dependencies: `RegistryValue`, `RegistryKey`.
- Integration role: In container/VM config and restore workflows.
- Risks: Registry edits are high-impact and hard to roll back.
- Study notes: Enforce strict validation on hive/path and type/value pairing.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/registry_hive.go`
- Purpose: Registry hive enum (manual addition).
- Important symbols/configuration: `System`, `Software`, `Security`, `Sam`.
- Dependencies: None.
- Integration role: Used by `RegistryKey`.
- Risks: Missing additional hives if host supports more.
- Study notes: Manual enums require maintenance against platform changes.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/registry_key.go`
- Purpose: Registry key identity and volatility.
- Important symbols/configuration: `Hive`, `Name`, `Volatile`.
- Dependencies: `RegistryHive`.
- Integration role: Referenced by registry value changes.
- Risks: Path string format not validated.
- Study notes: Distinguish volatile key semantics during restore/save.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/registry_value.go`
- Purpose: Registry value mutation descriptor.
- Important symbols/configuration: key/name/type plus multiple value fields (`String/Binary/DWord/QWord/CustomType`).
- Dependencies: `RegistryKey`, `RegistryValueType`.
- Integration role: Elements in `RegistryChanges.AddValues`.
- Risks: “one and only one value type” is comment-only, not enforced.
- Study notes: Build validation ensuring value field matches `Type_`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/registry_value_type.go`
- Purpose: Registry value type enum (manual).
- Important symbols/configuration: standard Windows types plus custom.
- Dependencies: None.
- Integration role: Used in `RegistryValue.Type_`.
- Risks: String constants must match host exact tokens.
- Study notes: Pair with parser/validator for mutually exclusive data fields.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/restore_state.go`
- Purpose: Restore-from-save or clone-template options.
- Important symbols/configuration: save-state path and template system ID.
- Dependencies: None.
- Integration role: `VirtualMachine.RestoreState`.
- Risks: Combining restore and template options may be invalid.
- Study notes: Confirm precedence and mutual exclusivity.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/save_options.go`
- Purpose: Save operation options.
- Important symbols/configuration: `SaveType`, `SaveStateFilePath`.
- Dependencies: None.
- Integration role: Input to save/checkpoint APIs.
- Risks: Typo in comment (“container”) suggests generated quality issues; type is untyped string.
- Study notes: Define save type constants upstream.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/scsi.go`
- Purpose: SCSI controller config.
- Important symbols/configuration: LUN-keyed `Attachments` map.
- Dependencies: `Attachment`.
- Integration role: `Devices.Scsi`.
- Risks: Map key is string for numeric LUN; conversion errors possible.
- Study notes: Standardize LUN string formatting in callers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/security_settings.go`
- Purpose: Security-relevant VM settings.
- Important symbols/configuration: `EnableTpm`, `Isolation`.
- Dependencies: `IsolationSettings`.
- Integration role: `VirtualMachine.SecuritySettings`.
- Risks: Security posture highly dependent on host support and defaults.
- Study notes: Treat as policy-controlled configuration.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/service_properties.go`
- Purpose: Generic service property query response wrapper.
- Important symbols/configuration: `Properties []json.RawMessage` (manual improvement from `[]interface{}`).
- Dependencies: `encoding/json`.
- Integration role: Lets callers decode each property into concrete types without remarshal.
- Risks: Caller still must map index/order to expected types correctly.
- Study notes: Good pattern for performance and type-safe staged decode.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/shared_memory_configuration.go`
- Purpose: Shared memory region configuration aggregate.
- Important symbols/configuration: `Regions []SharedMemoryRegion`.
- Dependencies: `SharedMemoryRegion`.
- Integration role: `Devices.SharedMemory`.
- Risks: Region overlap/size constraints not encoded.
- Study notes: Validate alignment and range rules in host-specific code.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/shared_memory_region.go`
- Purpose: One shared memory region mapping config.
- Important symbols/configuration: section name, offset/length, guest write visibility flags.
- Dependencies: None.
- Integration role: Region entries in shared memory config.
- Risks: `int32` offsets/length may limit large mappings.
- Study notes: Check if offset/length units are bytes.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/shared_memory_region_info.go`
- Purpose: Runtime info for mapped shared memory region.
- Important symbols/configuration: section name and guest physical address.
- Dependencies: None.
- Integration role: `Properties.SharedMemoryRegionInfo`.
- Risks: `int32` GPA may be insufficient for large address spaces.
- Study notes: Confirm whether this is relative/low address segment.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/silo_properties.go`
- Purpose: Windows silo job metadata.
- Important symbols/configuration: `Enabled`, `JobName`.
- Dependencies: None.
- Integration role: Property query domain for container isolation internals.
- Risks: Mostly informational; name may expose host internals.
- Study notes: Useful for debugging job object linkage.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/statistics.go`
- Purpose: Container runtime stats snapshot.
- Important symbols/configuration: timestamps, uptime, processor/memory/storage stats.
- Dependencies: `time`, `ProcessorStats`, `MemoryStats`, `StorageStats`.
- Integration role: `Properties.Statistics`.
- Risks: Snapshot timing and clock skew interpretation.
- Study notes: Ensure uptime unit (100ns) conversions are consistent.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/storage.go`
- Purpose: Container layered storage configuration.
- Important symbols/configuration: parent `Layers`, writable `Path`, optional QoS.
- Dependencies: `Layer`, `StorageQoS`.
- Integration role: `Container.Storage`.
- Risks: Layer order and scratch path correctness are critical.
- Study notes: Verify layer chain construction from image metadata.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/storage_qo_s.go`
- Purpose: Storage throttling settings.
- Important symbols/configuration: `IopsMaximum`, `BandwidthMaximum`.
- Dependencies: None.
- Integration role: Used in container storage and VM storage QoS.
- Risks: Untyped units (bytes/sec?) rely on external contract.
- Study notes: Confirm whether zero disables limits or means default.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/storage_stats.go`
- Purpose: Storage I/O counters.
- Important symbols/configuration: normalized read/write counts and byte totals.
- Dependencies: None.
- Integration role: `Statistics.Storage`.
- Risks: “Normalized” metric meaning is unspecified here.
- Study notes: Document normalization basis for observability consumers.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/system_time.go`
- Purpose: Windows-style system time struct.
- Important symbols/configuration: date/time components including day-of-week and milliseconds.
- Dependencies: None.
- Integration role: Used in timezone/DST config.
- Risks: No timezone context embedded.
- Study notes: Keep with `TimeZoneInformation` to avoid ambiguity.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/time_zone_information.go`
- Purpose: Time zone and DST transition data.
- Important symbols/configuration: bias values, standard/daylight names and dates.
- Dependencies: `SystemTime`.
- Integration role: VM time configuration pathways.
- Risks: DST rules can become outdated.
- Study notes: Validate against host locale/timezone policies.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/topology.go`
- Purpose: Aggregate VM compute topology config.
- Important symbols/configuration: `Memory`, `Processor`, `Numa`.
- Dependencies: `VirtualMachineMemory`, `VirtualMachineProcessor`, `Numa`.
- Integration role: `VirtualMachine.ComputeTopology`.
- Risks: Inter-field constraints not encoded by schema types.
- Study notes: Build holistic validator across all three sub-objects.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/uefi.go`
- Purpose: UEFI firmware settings.
- Important symbols/configuration: debugger toggle, secure boot template fields, boot entry override, console setting.
- Dependencies: `UefiBootEntry`.
- Integration role: `Chipset.Uefi`.
- Risks: Secure boot template fields could conflict if both set.
- Study notes: Determine precedence between template name and template ID.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/uefi_boot_entry.go`
- Purpose: UEFI boot entry descriptor.
- Important symbols/configuration: device type/path, disk number, optional data, VMBFS root path.
- Dependencies: None.
- Integration role: `Uefi.BootThis`.
- Risks: Device path correctness is platform-specific and fragile.
- Study notes: Keep boot entry generation centralized.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/version.go`
- Purpose: Major/minor schema version structure.
- Important symbols/configuration: `Major`, `Minor`.
- Dependencies: None.
- Integration role: Used widely in system and guest capability negotiation.
- Risks: Version compatibility logic is external, not encoded here.
- Study notes: Important for gating newer fields.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/video_monitor.go`
- Purpose: Virtual display monitor settings.
- Important symbols/configuration: horizontal/vertical resolution and connection options.
- Dependencies: `RdpConnectionOptions`.
- Integration role: `Devices.VideoMonitor`.
- Risks: Unsupported resolution combos may fail or fallback.
- Study notes: Coordinate with enhanced video settings for interactive sessions.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_machine.go`
- Purpose: Primary VM creation configuration schema.
- Important symbols/configuration: version, reset behavior, chipset/topology/devices, state restore, registry, QoS, debug, guest connection, security.
- Dependencies: many sibling core types.
- Integration role: `ComputeSystem.VirtualMachine`.
- Risks: Broad optional surface; schema 2.4 autogen with mixed manual edits elsewhere may drift.
- Study notes: This is a central anchor file for VM lifecycle features.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_machine_memory.go`
- Purpose: Rich VM memory configuration.
- Important symbols/configuration: size/backing, overcommit and hint features, deferred commit, MMIO gaps/base, SLIT type.
- Dependencies: `MemoryBackingType`, `VirtualSlitType`.
- Integration role: `Topology.Memory`.
- Risks: Many advanced knobs require host/guest support alignment.
- Study notes: Validate combinations with NUMA and device MMIO needs.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_machine_processor.go`
- Purpose: VM vCPU scheduling configuration.
- Important symbols/configuration: count/limit/weight/reservation plus CPU group and NUMA processor settings.
- Dependencies: `CpuGroup`, `NumaProcessors`.
- Integration role: `Topology.Processor`.
- Risks: Conflicting constraints between CPU group and NUMA settings.
- Study notes: Align units of `Limit`/`Reservation` with processor limits APIs.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_node_info.go`
- Purpose: Runtime per-virtual-NUMA-node info.
- Important symbols/configuration: node index, physical node mapping, vCPU count, memory pages used.
- Dependencies: None.
- Integration role: part of `MemoryInformationForVm`.
- Risks: `int32` may constrain larger values.
- Study notes: Useful for runtime balancing and placement diagnosis.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_p_mem_controller.go`
- Purpose: Persistent memory controller configuration.
- Important symbols/configuration: PMem device map, max count/size, backing mode.
- Dependencies: `VirtualPMemDevice`.
- Integration role: `Devices.VirtualPMem`.
- Risks: Backing string untyped; capacity constraints must match host limits.
- Study notes: Compare with mapping type in newer schema (`VirtualPMemMapping`).

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_p_mem_device.go`
- Purpose: One virtual PMem device mapping.
- Important symbols/configuration: host path, read-only, image format.
- Dependencies: None.
- Integration role: entries in PMem controller map.
- Risks: Path/image format incompatibilities.
- Study notes: Validate format against guest support.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_p_mem_mapping.go`
- Purpose: Simplified PMem mapping object in newer schema.
- Important symbols/configuration: host path and image format.
- Dependencies: None.
- Integration role: likely used in modify/query pathways for PMem.
- Risks: No read-only flag unlike older device type; semantic differences possible.
- Study notes: Track where this replaces `VirtualPMemDevice`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_pci_device.go`
- Purpose: Virtual PCI device config with optional NUMA affinity propagation.
- Important symbols/configuration: function list and experimental `PropagateNumaAffinity`.
- Dependencies: `VirtualPciFunction`.
- Integration role: values in `Devices.VirtualPci`.
- Risks: JSON tag omission style and experimental field introduce compatibility risk.
- Study notes: Feature-gate by host build/schema version.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_pci_function.go`
- Purpose: One virtual PCI function mapping.
- Important symbols/configuration: `DeviceInstancePath`, `VirtualFunction`.
- Dependencies: None.
- Integration role: entries in virtual PCI device.
- Risks: Pre-release support note; field tags rely on default names.
- Study notes: Validate path format from device enumeration outputs.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_slit_type.go`
- Purpose: Enum controlling virtual SLIT behavior.
- Important symbols/configuration: `None`, `Firmware`, `Measured`, `FirmwareFallbackMeasured`.
- Dependencies: None.
- Integration role: `VirtualMachineMemory.SlitType`.
- Risks: Typo in comment (“ne”) hints generator artifacts, not runtime issue.
- Study notes: Determine guest OS support for each SLIT mode.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_smb.go`
- Purpose: Virtual SMB share controller config.
- Important symbols/configuration: share list and direct file mapping size.
- Dependencies: `VirtualSmbShare`.
- Integration role: `Devices.VirtualSmb`.
- Risks: Direct mapping size tuning impacts performance and memory.
- Study notes: Compare with Plan9 for cross-guest file sharing choices.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_smb_share.go`
- Purpose: One virtual SMB share entry.
- Important symbols/configuration: name/path/allowed files/options.
- Dependencies: `VirtualSmbShareOptions`.
- Integration role: `VirtualSmb.Shares`.
- Risks: Broad host path exposure if options/allow-list are loose.
- Study notes: Validate file restrictions when `RestrictFileAccess` is used.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/virtual_smb_share_options.go`
- Purpose: Detailed SMB share behavior/security/perf toggles.
- Important symbols/configuration: large set of bool flags (RO, caching, oplocks, locks, notify, direct map, single-file mapping, etc.).
- Dependencies: None.
- Integration role: Per-share options in virtual SMB config.
- Risks: Many interacting flags; misconfiguration can break semantics or security.
- Study notes: Create preset profiles for common workloads to reduce config entropy.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/vm_memory.go`
- Purpose: Runtime VM memory status values.
- Important symbols/configuration: available/buffer/reserved/assigned memory and balancing flags.
- Dependencies: None.
- Integration role: Nested in `MemoryInformationForVm`.
- Risks: Mixed units and signedness (`int32` + `uint64`).
- Study notes: Confirm whether available values are pages/MB/bytes.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/vm_processor_limits.go`
- Purpose: VM processor scheduling limit modification payload.
- Important symbols/configuration: `Limit`, `Weight`, `Reservation`, `MaximumFrequencyMHz`.
- Dependencies: None.
- Integration role: Used for runtime processor limit updates.
- Risks: Unit/range misunderstandings can starve or overcommit VMs.
- Study notes: Keep consistent with `VirtualMachineProcessor` semantics.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/windows_crash_reporting.go`
- Purpose: Windows guest crash dump settings.
- Important symbols/configuration: dump filename, max size, dump type.
- Dependencies: None.
- Integration role: nested under `GuestCrashReporting`.
- Risks: Dump path/size policies affect disk pressure and incident forensics.
- Study notes: Define secure retention and cleanup behavior.

