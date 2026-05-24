# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema2/container_credential_guard_hv_socket_service_config.go

Source group: `group-028662-fe2a5d64c900`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attachment.go`
- **Purpose:** Defines SCSI/virtual disk attachment options used in VM/controller storage maps.
- **Important symbols/config:** `Attachment` fields control path/type, cache/flush behavior, write hardening, sparse/compressed handling, and VHD extensibility (`ExtensibleVirtualDiskType`).
- **Dependencies/integration/risks/study notes:** Referenced by `Scsi.Attachments`; many flags are low-level and host-build sensitive. Risk of invalid combinations (e.g., caching + durability flags). Study exact HCS semantics for each boolean before policy defaults.

### `battery.go`
- **Purpose:** Marker type for exposing a virtual battery device.
- **Important symbols/config:** Empty `Battery` struct.
- **Dependencies/integration/risks/study notes:** Used as `Devices.Battery`; presence likely toggles feature. Risk: unclear behavior due to no parameters. Study expected defaults from HCS docs/tests.

### `cache_query_stats_response.go`
- **Purpose:** Carries cache/QoS telemetry values.
- **Important symbols/config:** `L3OccupancyBytes`, `L3TotalBwBytes`, `L3LocalBwBytes` (`int32`).
- **Dependencies/integration/risks/study notes:** Standalone response DTO for property queries. Risk: `int32` may under-represent large counters. Study unit/time window interpretation.

### `chipset.go`
- **Purpose:** VM firmware/chipset configuration.
- **Important symbols/config:** `Uefi`, serial/tag fields, `UseUtc`, optional `LinuxKernelDirect`, `FirmwareFile`.
- **Dependencies/integration/risks/study notes:** Embedded in `VirtualMachine.Chipset`; coordinates boot behavior and identity metadata. Risk: schema-version-gated fields (`LinuxKernelDirect`). Study host build requirements.

### `cimfs.go`
- **Purpose:** Defines a CIMFS mount request.
- **Important symbols/config:** `CimMount` with `ImagePath`, `FileSystemName`, `VolumeGuid`, `MountFlags`.
- **Dependencies/integration/risks/study notes:** Used by newer (v2.5) storage/mount flows. Risk from mount flag misuse and path trust. Study valid flags and lifecycle (mount/unmount ownership).

### `close_handle.go`
- **Purpose:** Payload for closing process stdio handles.
- **Important symbols/config:** `CloseHandle.Handle` typed as `guestrequest.STDIOHandle` (manual fix from generated string).
- **Dependencies/integration/risks/study notes:** Used via `ProcessModifyRequest`. Depends on `internal/protocol/guestrequest`. Risk: wrong handle enum closes unintended stream; manual type drift to monitor on regen.

### `com_port.go`
- **Purpose:** VM COM port mapping configuration.
- **Important symbols/config:** `NamedPipe` target and `OptimizeForDebugger`.
- **Dependencies/integration/risks/study notes:** Used in `Devices.ComPorts`. Risk: exposed host pipe path and debugging latency tradeoffs. Study security ACLs on named pipes.

### `compute_system.go`
- **Purpose:** Top-level HCS compute-system creation model.
- **Important symbols/config:** `Owner`, `SchemaVersion`, hosting/hosted IDs, mutually exclusive `Container` vs `VirtualMachine`, and termination behavior.
- **Dependencies/integration/risks/study notes:** Core create payload sent to HCS. Risk: invalid mixed-mode configs and untyped `HostedSystem interface{}`. Study caller-side validation rules.

### `configuration.go`
- **Purpose:** Swagger client config/auth context helpers.
- **Important symbols/config:** context keys (`ContextOAuth2`, etc.), `BasicAuth`, `APIKey`, `Configuration`, `NewConfiguration`.
- **Dependencies/integration/risks/study notes:** Depends on `net/http`; mainly client scaffolding, not VM schema. Risk: auth material passed via context/plain structs. Study whether this is actually used in hcsshim runtime paths.

### `console_size.go`
- **Purpose:** Console resize payload model.
- **Important symbols/config:** `ConsoleSize{Height,Width uint16}` with manual correction from generated `int32`.
- **Dependencies/integration/risks/study notes:** Used by `ProcessModifyRequest`. Risk: generator reversion of local fix; width/height ordering confusion. Study call sites for dimension ordering.

### `container.go`
- **Purpose:** Container-specific compute configuration.
- **Important symbols/config:** Guest OS, storage, mapped dirs/pipes, memory/CPU/network, hvsocket, credential guard, registry/device namespace.
- **Dependencies/integration/risks/study notes:** Embedded in `ComputeSystem`/`HostedSystem`. Risk: large cross-object consistency matrix (paths, namespaces, devices). Study minimal valid config sets for WCOW/LCOW.

### `container_credential_guard_add_instance_request.go`
- **Purpose:** Request model to add a credential guard instance.
- **Important symbols/config:** `Id`, `CredentialSpec`, `Transport`.
- **Dependencies/integration/risks/study notes:** Used in credential guard modify operations (v2.4). Risk: sensitive credential spec transport mismatch. Study accepted transport values.

### `container_credential_guard_hv_socket_service_config.go`
- **Purpose:** Associates a credential guard service ID with hvsocket config.
- **Important symbols/config:** `ServiceId`, `ServiceConfig *HvSocketServiceConfig`.
- **Dependencies/integration/risks/study notes:** Links credential guard to VM comms policy. Risk: permissive SDDL descriptors. Study secure defaults for bind/connect descriptors.

### `container_credential_guard_instance.go`
- **Purpose:** Runtime view of one credential guard instance.
- **Important symbols/config:** `Id`, `CredentialGuard *ContainerCredentialGuardState`, `HvSocketConfig`.
- **Dependencies/integration/risks/study notes:** Returned in system info and used for management flows. Risk: exposing endpoint/cookie metadata. Study redaction requirements for logs.

### `container_credential_guard_modify_operation.go`
- **Purpose:** Enum for credential guard mutations.
- **Important symbols/config:** `AddInstance`, `RemoveInstance`.
- **Dependencies/integration/risks/study notes:** Consumed by operation request wrappers. Risk: stringly-typed op mismatch. Study server behavior on unknown operation strings.

### `container_credential_guard_operation_request.go`
- **Purpose:** Envelope for credential guard operations.
- **Important symbols/config:** `Operation`, untyped `OperationDetails interface{}`.
- **Dependencies/integration/risks/study notes:** Must pair with add/remove detail structs. Risk: runtime type ambiguity and marshal/unmarshal errors. Study dispatch patterns in callers.

### `container_credential_guard_remove_instance_request.go`
- **Purpose:** Request model to remove an instance.
- **Important symbols/config:** `Id`.
- **Dependencies/integration/risks/study notes:** Used as `OperationDetails` for remove op. Risk: stale/missing ID handling. Study idempotency behavior.

### `container_credential_guard_state.go`
- **Purpose:** Config/state for credential guard connection.
- **Important symbols/config:** `Cookie`, `RpcEndpoint`, `Transport`, `CredentialSpec`.
- **Dependencies/integration/risks/study notes:** Embedded in container and instance models. Risk: sensitive fields in memory/logs. Study secret handling and lifecycle.

### `container_credential_guard_system_info.go`
- **Purpose:** Service/system-level list of credential guard instances.
- **Important symbols/config:** `Instances []ContainerCredentialGuardInstance`.
- **Dependencies/integration/risks/study notes:** Query response surface for management tooling. Risk: stale state under concurrent updates. Study synchronization expectations.

### `container_memory_information.go`
- **Purpose:** Container-visible memory usage metrics.
- **Important symbols/config:** total/usage/commit/shared/limit/peak fields (`int32`).
- **Dependencies/integration/risks/study notes:** Likely included in property responses. Risk: `int32` limits for byte counters. Study whether values are bytes or scaled units in practice.

### `cpu_group.go`
- **Purpose:** Identifies a host CPU group target.
- **Important symbols/config:** `CpuGroup.Id`.
- **Dependencies/integration/risks/study notes:** Referenced by VM processor config. Risk: nonexistent group IDs causing create/start failure. Study host-side CPU group provisioning flow.

### `cpu_group_affinity.go`
- **Purpose:** Defines LP affinity membership for a CPU group.
- **Important symbols/config:** `LogicalProcessorCount`, explicit `LogicalProcessors`.
- **Dependencies/integration/risks/study notes:** Used within `CpuGroupConfig`. Risk: count/list mismatch and invalid LP indexes. Study validation rules.

### `cpu_group_config.go`
- **Purpose:** Full CPU group configuration object.
- **Important symbols/config:** `GroupId`, `Affinity`, `GroupProperties`, `HypervisorGroupId`.
- **Dependencies/integration/risks/study notes:** Returned by service property queries. Risk: property code/value interpretation errors. Study mapping to Hyper-V APIs.

### `cpu_group_configurations.go`
- **Purpose:** Wrapper for service query response containing groups.
- **Important symbols/config:** `CpuGroups []CpuGroupConfig`.
- **Dependencies/integration/risks/study notes:** Used when querying host processor service properties. Risk minimal; study serialization compatibility across versions.

### `cpu_group_operations.go`
- **Purpose:** CPU group service operation enum.
- **Important symbols/config:** `CreateGroup`, `DeleteGroup`, `SetProperty`.
- **Dependencies/integration/risks/study notes:** Used by host processor modification requests. Risk: string op drift. Study operation/detail struct pairing.

### `cpu_group_property.go`
- **Purpose:** CPU group tunable property codes and value holder.
- **Important symbols/config:** constants for capacity/scheduling/idle reserve; `CpuGroupProperty{PropertyCode,PropertyValue}`.
- **Dependencies/integration/risks/study notes:** Used in `CpuGroupConfig` and set-property operations. Risk: raw `uint32` codes reduce type safety. Study valid value ranges per code.

### `create_group_operation.go`
- **Purpose:** Details payload for create CPU group op.
- **Important symbols/config:** `GroupId`, LP count, LP list.
- **Dependencies/integration/risks/study notes:** Used in `HostProcessorModificationRequest.OperationDetails`. Risk: inconsistent count/list. Study host constraints (NUMA boundaries, max groups).

### `debug_options.go`
- **Purpose:** VM crash/debug artifact output settings.
- **Important symbols/config:** paths for bugcheck/triple-fault/firmware dumps.
- **Dependencies/integration/risks/study notes:** Embedded in `VirtualMachine.DebugOptions`. Risk: writing sensitive dumps to insecure paths; disk pressure. Study retention and access controls.

### `delete_group_operation.go`
- **Purpose:** Details payload for delete CPU group op.
- **Important symbols/config:** `GroupId`.
- **Dependencies/integration/risks/study notes:** Used with `CPUGroupOperation=DeleteGroup`. Risk: deleting in-use groups. Study failure semantics and cleanup order.

### `device.go`
- **Purpose:** Container-assigned device descriptor.
- **Important symbols/config:** `DeviceType` enum (`ClassGuid`, `DeviceInstance`, `GpuMirror`), plus class GUID/location path fields.
- **Dependencies/integration/risks/study notes:** Used in `Container.AssignedDevices`. Risk: type-field mismatch and privileged hardware exposure. Study per-type required fields.

### `devices.go`
- **Purpose:** VM device tree configuration surface.
- **Important symbols/config:** maps/pointers for COM/SCSI/PMem/network/input/video/hvsocket/shares/iov/shared memory/virtual PCI.
- **Dependencies/integration/risks/study notes:** Central component of `VirtualMachine.Devices`. Risk: complex partial configs, experimental `VirtualPci` tag oddity (`json:",omitempty"`). Study generated vs manual tag correctness.

### `enhanced_mode_video.go`
- **Purpose:** Enhanced video/RDP connection configuration.
- **Important symbols/config:** `ConnectionOptions *RdpConnectionOptions`.
- **Dependencies/integration/risks/study notes:** Used in VM device config. Risk: access SID misconfiguration exposing console. Study interaction with `VideoMonitor`.

### `firmware.go`
- **Purpose:** Experimental firmware file parameters holder.
- **Important symbols/config:** `FirmwareFile.Parameters []byte`.
- **Dependencies/integration/risks/study notes:** Referenced by `Chipset.FirmwareFile`. Risk: pre-release field instability. Study consuming build versions and binary format expectations.

### `flexible_io_device.go`
- **Purpose:** Flexible I/O virtualization device config entry.
- **Important symbols/config:** `EmulatorId`, `HostingModel`, `Configuration []string`.
- **Dependencies/integration/risks/study notes:** Used in `Devices.FlexibleIov`. Risk: opaque configuration strings and compatibility drift. Study provider-specific schemas.

### `guest_connection.go`
- **Purpose:** Controls host↔guest service transport behavior.
- **Important symbols/config:** `UseVsock`, `UseConnectedSuspend`.
- **Dependencies/integration/risks/study notes:** Embedded in `VirtualMachine.GuestConnection`. Risk: transport incompatibility with guest agents. Study VM OS support matrix.

### `guest_connection_info.go`
- **Purpose:** Runtime-reported guest protocol capabilities.
- **Important symbols/config:** `SupportedSchemaVersions`, `ProtocolVersion`, `GuestDefinedCapabilities *interface{}`.
- **Dependencies/integration/risks/study notes:** Included in `Properties`. Risk: doubly-indirected untyped capability payload complicates decoding. Study concrete shapes from real responses.

### `guest_crash_reporting.go`
- **Purpose:** Guest crash report settings wrapper.
- **Important symbols/config:** `WindowsCrashSettings *WindowsCrashReporting`.
- **Dependencies/integration/risks/study notes:** Used in `Devices.GuestCrashReporting`. Risk: Windows-specific assumptions for non-Windows guests. Study cross-OS behavior.

### `guest_os.go`
- **Purpose:** Basic guest OS identity input.
- **Important symbols/config:** `HostName`.
- **Dependencies/integration/risks/study notes:** Part of container config. Risk minimal; study hostname restrictions/normalization.

### `guest_state.go`
- **Purpose:** VM guest/runtime state persistence controls.
- **Important symbols/config:** file paths, file type, `ForceTransientState`.
- **Dependencies/integration/risks/study notes:** Used in `VirtualMachine.GuestState`. Risk: inconsistent persistent/transient semantics and stale templates. Study isolation-mode interaction.

### `host_processor_modify_request.go`
- **Purpose:** Host service request envelope for CPU group operations.
- **Important symbols/config:** `Operation CPUGroupOperation`, `OperationDetails interface{}`.
- **Dependencies/integration/risks/study notes:** Wraps create/delete/set-property payloads. Risk from untyped details and operation mismatch. Study dispatcher implementations.

### `hosted_system.go`
- **Purpose:** Lightweight hosted-system definition (container within host system).
- **Important symbols/config:** `SchemaVersion`, `Container`.
- **Dependencies/integration/risks/study notes:** Tied to `ComputeSystem.HostedSystem` scenarios. Risk: overlap/confusion with top-level `ComputeSystem.Container`. Study when each path is expected.

### `hv_socket.go`
- **Purpose:** HVSock settings for container/VM.
- **Important symbols/config:** `Config *HvSocketSystemConfig`, `EnablePowerShellDirect`.
- **Dependencies/integration/risks/study notes:** Used in container config and host integration. Risk: overly broad socket permissions. Study security descriptor defaults.

### `hv_socket_2.go`
- **Purpose:** Alternate/VM-scoped hvsocket wrapper type.
- **Important symbols/config:** `HvSocketConfig *HvSocketSystemConfig`.
- **Dependencies/integration/risks/study notes:** Used in `Devices.HvSocket`. Risk: duplicate type (`HvSocket` vs `HvSocket2`) can cause confusion. Study schema-version usage boundaries.

### `hv_socket_address.go`
- **Purpose:** GCS-applied local/parent address pair for hvsocket.
- **Important symbols/config:** `LocalAddress`, `ParentAddress`.
- **Dependencies/integration/risks/study notes:** v2.4 addressing control. Risk: malformed GUID/address strings. Study lifecycle (applied at start/restore).

### `hv_socket_service_config.go`
- **Purpose:** Per-service hvsocket ACL and behavior.
- **Important symbols/config:** bind/connect SDDL, `AllowWildcardBinds`, `Disabled`.
- **Dependencies/integration/risks/study notes:** entries in `HvSocketSystemConfig.ServiceTable` and credential guard configs. Risk: permissive ACLs or service disable races. Study SDDL templates.

### `hv_socket_system_config.go`
- **Purpose:** Default and per-service hvsocket policy for a system.
- **Important symbols/config:** default bind/connect SDDL, `ServiceTable map[string]HvSocketServiceConfig`.
- **Dependencies/integration/risks/study notes:** Core socket security policy used by `HvSocket`/`HvSocket2`. Risk: missing defaults creating unexpected access. Study precedence rules between defaults and table entries.

### `interrupt_moderation_mode.go`
- **Purpose:** Enum/value mappings for IOV interrupt moderation.
- **Important symbols/config:** name/value constants and `InterruptModerationValueToName` map.
- **Dependencies/integration/risks/study notes:** Used by `IovSettings`. Risk: dual representations (string and numeric) can diverge. Study whether reverse map is needed/maintained.

### `iov_settings.go`
- **Purpose:** I/O virtualization offload tuning for NICs.
- **Important symbols/config:** pointer fields `OffloadWeight`, `QueuePairsRequested`, `InterruptModeration`.
- **Dependencies/integration/risks/study notes:** Embedded in `NetworkAdapter`. Risk: nil vs zero semantics are significant. Study defaults applied by HCS/VMSwitch.

### `isolation_settings.go`
- **Purpose:** Security isolation/debug launch parameters.
- **Important symbols/config:** `IsolationType`, debug host/port, `LaunchData`, `HclEnabled`.
- **Dependencies/integration/risks/study notes:** Nested under `SecuritySettings`. Risk: debug fields may expose sensitive control paths. Study production hardening policy.

### `keyboard.go`
- **Purpose:** Marker type for virtual keyboard device.
- **Important symbols/config:** Empty `Keyboard` struct.
- **Dependencies/integration/risks/study notes:** Used in `Devices.Keyboard`. Risk low; study if presence alone toggles input channel.

### `layer.go`
- **Purpose:** Container filesystem layer descriptor.
- **Important symbols/config:** `FileSystemFilterType` enum (`UnionFS`, `WCIFS`), `Layer{Id,Path,PathType,Cache}`.
- **Dependencies/integration/risks/study notes:** Used in `Storage.Layers`. Risk: path type/cache mismatch impacting correctness/perf. Study WCIFS vs UnionFS applicability.

### `linux_kernel_direct.go`
- **Purpose:** Direct Linux kernel boot inputs.
- **Important symbols/config:** `KernelFilePath`, `InitRdPath`, `KernelCmdLine`.
- **Dependencies/integration/risks/study notes:** Optional in `Chipset` for newer builds. Risk: boot failure from invalid kernel/initrd paths. Study secure cmdline handling.

### `logical_processor.go`
- **Purpose:** Host logical processor topology entry.
- **Important symbols/config:** LP/node/package/core/root VP indices.
- **Dependencies/integration/risks/study notes:** Used by `ProcessorTopology`. Risk: interpretation errors across architectures. Study mapping to Hyper-V topology docs.

### `mapped_directory.go`
- **Purpose:** Host-directory mount into container.
- **Important symbols/config:** host path/type, container path, `ReadOnly`.
- **Dependencies/integration/risks/study notes:** Part of `Container.MappedDirectories`. Risk: host path escape/permissions leakage. Study normalization and ACL checks.

### `mapped_pipe.go`
- **Purpose:** Host pipe mapping into container namespace.
- **Important symbols/config:** `ContainerPipeName`, host path/type.
- **Dependencies/integration/risks/study notes:** Part of `Container.MappedPipes`. Risk: pipe endpoint privilege boundary issues. Study expected host path formats.

### `memory.go`
- **Purpose:** Simple container memory size setting.
- **Important symbols/config:** `Memory.SizeInMB`.
- **Dependencies/integration/risks/study notes:** Used in container config. Risk: unit misunderstanding (MB vs MiB) and overcommit assumptions. Study interplay with host limits.

### `memory_backing_type.go`
- **Purpose:** Memory backing mode enum.
- **Important symbols/config:** `Physical`, `Virtual`, `Hybrid`.
- **Dependencies/integration/risks/study notes:** Referenced by `VirtualMachineMemory.Backing` and NUMA settings. Risk: host support variance. Study effect on performance/isolation.

### `memory_information_for_vm.go`
- **Purpose:** VM memory/property query response model.
- **Important symbols/config:** node count, aggregate `VmMemory`, per-node `VirtualNodeInfo`.
- **Dependencies/integration/risks/study notes:** Exposed via `Properties.Memory`. Risk: stale snapshots under dynamic memory. Study sampling/refresh timing.

### `memory_stats.go`
- **Purpose:** Runtime memory stats for container/VM.
- **Important symbols/config:** commit bytes/peak/private working set.
- **Dependencies/integration/risks/study notes:** Included in `Statistics.Memory`. Risk low; study counter reset behavior across lifecycle events.

### `model_container_definition_device.go`
- **Purpose:** Device extension namespace entry point for containers.
- **Important symbols/config:** `DeviceExtension []DeviceExtension` (`json:"device_extension"` naming).
- **Dependencies/integration/risks/study notes:** Used by `Container.AdditionalDeviceNamespace`. Risk: snake_case JSON differs from most schema fields; study compatibility expectations.

### `model_device_category.go`
- **Purpose:** Device category grouping in extension namespace.
- **Important symbols/config:** `Name`, `InterfaceClass []InterfaceClass`.
- **Dependencies/integration/risks/study notes:** Nested inside device namespace models. Risk: category names likely contract-sensitive. Study allowed identifiers.

### `model_device_extension.go`
- **Purpose:** Combines device category and namespace extension data.
- **Important symbols/config:** `DeviceCategory`, `Namespace *DeviceExtensionNamespace`.
- **Dependencies/integration/risks/study notes:** Building block for additional device namespace injection. Risk: partial definitions producing unusable namespace. Study minimal required fields.

### `model_device_instance.go`
- **Purpose:** Specific device instance declaration for namespace.
- **Important symbols/config:** `Id`, `LocationPath`, `PortName`, interface classes.
- **Dependencies/integration/risks/study notes:** Used by `DeviceNamespace.DeviceInstance`. Risk: stale location paths across reboots. Study stable identity strategy.

### `model_device_namespace.go`
- **Purpose:** Full device namespace projection.
- **Important symbols/config:** `RequiresDriverstore`, category list, instance list.
- **Dependencies/integration/risks/study notes:** Under `DeviceExtensionNamespace.Device`. Risk: driverstore requirement mismatches guest image content. Study driver injection workflow.

### `model_interface_class.go`
- **Purpose:** Interface-class filter/selector definition.
- **Important symbols/config:** `Type_`, `Identifier`, `Recurse`.
- **Dependencies/integration/risks/study notes:** Used by category/instance definitions. Risk: recursive selection unintentionally broad. Study exact matching semantics.

### `model_namespace.go`
- **Purpose:** Root namespace extension wrapper for object/device namespaces.
- **Important symbols/config:** `Ob *ObjectNamespace`, `Device *DeviceNamespace`.
- **Dependencies/integration/risks/study notes:** Consumed via `DeviceExtension.Namespace`. Risk: object namespace manipulations can affect IPC/security. Study safe allowed object paths.

### `model_object_directory.go`
- **Purpose:** Hierarchical object-directory clone/shadow/symlink structure.
- **Important symbols/config:** `Name`, `Clonesd`, `Shadow`, nested symlinks/directories.
- **Dependencies/integration/risks/study notes:** Part of object namespace projection. Risk: typo-prone fields (`Clonesd`) and deep recursive structures. Study intended field spelling from upstream schema.

### `model_object_namespace.go`
- **Purpose:** Object namespace root declaration.
- **Important symbols/config:** `Shadow`, `Symlink`, `Objdir`.
- **Dependencies/integration/risks/study notes:** Used in `DeviceExtensionNamespace.Ob`. Risk: host object namespace exposure. Study least-privilege namespace shaping.

### `model_object_symlink.go`
- **Purpose:** Object namespace symlink mapping entry.
- **Important symbols/config:** name/path/scope/clone path/access mask.
- **Dependencies/integration/risks/study notes:** Nested in object namespace models. Risk: incorrect access masks or clone paths causing privilege issues. Study mask value conventions.

### `modification_request.go`
- **Purpose:** Generic property modification envelope.
- **Important symbols/config:** `PropertyType`, untyped `Settings`.
- **Dependencies/integration/risks/study notes:** Common mutation payload across compute/system APIs. Risk: runtime typing errors. Study property-to-settings contract table.

### `modify_setting_request.go`
- **Purpose:** Guest/system modify-setting RPC request body.
- **Important symbols/config:** `ResourcePath`, typed `RequestType`, `Settings`, `GuestRequest` (manual type adjustments).
- **Dependencies/integration/risks/study notes:** Depends on `guestrequest`; central in dynamic config updates. Risk: untyped payload and schema drift on manual fixes. Study known resource paths and request types.

### `mouse.go`
- **Purpose:** Marker type for virtual mouse device.
- **Important symbols/config:** Empty `Mouse` struct.
- **Dependencies/integration/risks/study notes:** Used in `Devices.Mouse`; risk minimal. Study whether additional settings exist in newer schema.

### `network_adapter.go`
- **Purpose:** VM network adapter definition.
- **Important symbols/config:** `EndpointId`, `MacAddress`, optional `IovSettings`.
- **Dependencies/integration/risks/study notes:** Stored under `Devices.NetworkAdapters`. Risk: endpoint/MAC conflicts and IOV host dependency. Study endpoint lifecycle with HNS.

### `networking.go`
- **Purpose:** Container networking policy and namespace linkage.
- **Important symbols/config:** DNS flags/search list, shared container name, namespace, adapter IDs.
- **Dependencies/integration/risks/study notes:** Used in `Container.Networking`. Risk: namespace string format differs by OS. Study WCOW vs LCOW field usage.

### `numa.go`
- **Purpose:** VM NUMA topology configuration.
- **Important symbols/config:** virtual node count, preferred physical nodes, `Settings []NumaSetting`, `MaxSizePerNode`.
- **Dependencies/integration/risks/study notes:** Part of `Topology.Numa`. Risk: invalid mappings harming startup/perf. Study host NUMA discovery and bounds.

### `numa_node.go`
- **Purpose:** Maps virtual NUMA node index to physical node.
- **Important symbols/config:** `VirtualNodeIndex`, `PhysicalNodeIndex`.
- **Dependencies/integration/risks/study notes:** Likely used in topology/property APIs. Risk low; study whether bidirectional completeness required.

### `numa_node_memory.go`
- **Purpose:** Reports memory capacity/availability per physical NUMA node.
- **Important symbols/config:** total/available pages.
- **Dependencies/integration/risks/study notes:** Informational query type. Risk: page-size assumptions when converting to bytes. Study platform page size used by API.

### `numa_node_processor.go`
- **Purpose:** Reports processor assignment/availability on a NUMA node.
- **Important symbols/config:** assigned vs available processor totals.
- **Dependencies/integration/risks/study notes:** Supports scheduling/topology planning. Risk low; study whether totals are LPs or VPs.

### `numa_processors.go`
- **Purpose:** VM processor-per-node/socket shaping.
- **Important symbols/config:** `CountPerNode Range{Max}`, `NodePerSocket`.
- **Dependencies/integration/risks/study notes:** Referenced by `VirtualMachineProcessor.NumaProcessorsSettings`. Risk: unusual `Range` only has `Max`; semantics unclear. Study expected min/default behavior.

### `numa_setting.go`
- **Purpose:** Per-virtual-node NUMA placement and memory backing details.
- **Important symbols/config:** virtual/physical node+socket, processor/memory block counts, `MemoryBackingType`.
- **Dependencies/integration/risks/study notes:** In `Numa.Settings`. Risk: mismatch with overall memory/CPU totals. Study consistency checks.

### `pause_notification.go`
- **Purpose:** Guest-visible pause reason payload.
- **Important symbols/config:** `Reason`.
- **Dependencies/integration/risks/study notes:** Used by `PauseOptions.HostedNotification`. Risk low; study accepted reason strings for guest components.

### `pause_options.go`
- **Purpose:** Options for pause/suspend operations.
- **Important symbols/config:** `SuspensionLevel`, optional hosted notification.
- **Dependencies/integration/risks/study notes:** Passed to pause API calls. Risk: unsupported suspension level strings. Study valid enum-like values from HCS docs.

### `plan9.go`
- **Purpose:** Plan9 file sharing config root.
- **Important symbols/config:** `Shares []Plan9Share`.
- **Dependencies/integration/risks/study notes:** Part of `Devices.Plan9`. Risk: guest compatibility/security exposure through shared paths. Study when Plan9 is preferred vs VSMB.

### `plan9_share.go`
- **Purpose:** Single Plan9 share definition.
- **Important symbols/config:** share identity/path/port/flags/read-only/allowed files.
- **Dependencies/integration/risks/study notes:** Nested in `Plan9`. Risk: `Flags` are private/opaque plus separate booleans can conflict. Study precedence between flags and explicit fields.

### `process_details.go`
- **Purpose:** Process listing item returned from container.
- **Important symbols/config:** PID/image/time/cpu/memory counters.
- **Dependencies/integration/risks/study notes:** Used in `Properties.ProcessList`. Risk: `int32` for time/memory counters may truncate. Study counter units and wrap behavior.

### `process_modify_request.go`
- **Purpose:** Modify-process RPC payload.
- **Important symbols/config:** typed `Operation`, optional `ConsoleSize`, `CloseHandle`.
- **Dependencies/integration/risks/study notes:** Depends on `guestrequest`; used for interactive process management. Risk: operation/payload mismatch. Study allowed operation set.

### `process_parameters.go`
- **Purpose:** Process creation parameters inside container/guest.
- **Important symbols/config:** command/user/env/stdio/console/session flags.
- **Dependencies/integration/risks/study notes:** Core of exec/start operations. Risk: conflicting command fields (`CommandLine` vs `CommandArgs`) and console flags. Study OS-specific support notes.

### `process_status.go`
- **Purpose:** Process wait/status result.
- **Important symbols/config:** `ProcessId`, `Exited`, `ExitCode` (manual uint32 fixes), `LastWaitResult`.
- **Dependencies/integration/risks/study notes:** Returned by process APIs. Risk: generator/manual type drift recurring. Study interpretation of `LastWaitResult`.

### `processor.go`
- **Purpose:** Container CPU resource controls.
- **Important symbols/config:** `Count`, `Maximum`, `Weight`.
- **Dependencies/integration/risks/study notes:** Used in `Container.Processor`. Risk: unclear units for `Maximum` (often 1/10000). Study mapping to job/cgroup limits.

### `processor_stats.go`
- **Purpose:** CPU runtime statistics container.
- **Important symbols/config:** total/user/kernel runtime in 100ns.
- **Dependencies/integration/risks/study notes:** Included in `Statistics.Processor`. Risk low; study snapshot interval and reset behavior.

### `processor_topology.go`
- **Purpose:** Exposes detailed logical processor topology.
- **Important symbols/config:** LP count and list of `LogicalProcessor`.
- **Dependencies/integration/risks/study notes:** Queried via property type `PTProcessorTopology`. Risk: stale topology if host changes not reflected live. Study update semantics.

### `properties.go`
- **Purpose:** Comprehensive compute-system property/query response.
- **Important symbols/config:** identity/state/metrics/process list/shared memory/guest info plus LCOW `cgroup1` metrics extension.
- **Dependencies/integration/risks/study notes:** Depends on `containerd/cgroups/v3/cgroup1/stats`; central read-model for management tooling. Risk: mixed API and non-API fields (`LCOWMetrics`) and high payload variability. Study per-property optionality.

### `property_query.go`
- **Purpose:** Request selective property retrieval.
- **Important symbols/config:** `PropertyTypes []PropertyType`.
- **Dependencies/integration/risks/study notes:** Input to query APIs controlling response scope. Risk: requesting unsupported types across schema versions. Study fallback behavior.

### `property_type.go`
- **Purpose:** Enumerates known property query/modify targets.
- **Important symbols/config:** memory/statistics/process/CPU group/system GUID/etc.; includes manual `PTContainerCredentialGuard`.
- **Dependencies/integration/risks/study notes:** Used by `PropertyQuery` and `ModificationRequest`. Risk: manual constant drift from upstream swagger. Study version gating for each property.

### `rdp_connection_options.go`
- **Purpose:** RDP access parameters for video devices.
- **Important symbols/config:** `AccessSids`, `NamedPipe`.
- **Dependencies/integration/risks/study notes:** Used by `EnhancedModeVideo` and `VideoMonitor`. Risk: SID misconfiguration opens console access. Study ACL design.

### `registry_changes.go`
- **Purpose:** Registry delta set for guest/container startup.
- **Important symbols/config:** `AddValues []RegistryValue`, `DeleteKeys []RegistryKey`.
- **Dependencies/integration/risks/study notes:** Used in container and VM models. Risk: destructive key deletion and ordering issues. Study transaction/rollback behavior.

### `registry_hive.go`
- **Purpose:** Enum of registry hives (manual addition).
- **Important symbols/config:** `System`, `Software`, `Security`, `Sam`.
- **Dependencies/integration/risks/study notes:** Used by `RegistryKey`. Risk: only subset of hives covered. Study whether `Default/User` hives are intentionally excluded.

### `registry_key.go`
- **Purpose:** Registry key selector.
- **Important symbols/config:** `Hive`, `Name`, `Volatile`.
- **Dependencies/integration/risks/study notes:** Used in add/delete registry changes. Risk: volatile keys differing across boot sessions. Study path format expectations.

### `registry_value.go`
- **Purpose:** Registry value mutation payload.
- **Important symbols/config:** key/name/type and one-of data fields (`String/Binary/DWord/QWord/CustomType`).
- **Dependencies/integration/risks/study notes:** Used in `RegistryChanges.AddValues`. Risk: no compile-time one-of enforcement; `QWordValue` typed `int32` appears suspicious. Study whether this is schema bug or intended truncation.

### `registry_value_type.go`
- **Purpose:** Registry value type enum (manual addition).
- **Important symbols/config:** string/expanded/multi/binary/dword/qword/custom.
- **Dependencies/integration/risks/study notes:** Used by `RegistryValue.Type_`. Risk: naming differences (`D_WORD`) may confuse mappings. Study serialization expectations.

### `restore_state.go`
- **Purpose:** Restore/clone source references for VM startup.
- **Important symbols/config:** `SaveStateFilePath`, `TemplateSystemId`.
- **Dependencies/integration/risks/study notes:** Used in `VirtualMachine.RestoreState`. Risk: incompatible template/state versions. Study precedence when both fields are set.

### `save_options.go`
- **Purpose:** Save operation parameters.
- **Important symbols/config:** `SaveType`, `SaveStateFilePath`.
- **Dependencies/integration/risks/study notes:** Input to save APIs. Risk: typo in save path field comment suggests limited validation. Study valid `SaveType` values.

### `scsi.go`
- **Purpose:** SCSI controller definition.
- **Important symbols/config:** `Attachments map[string]Attachment` keyed by LUN-as-string.
- **Dependencies/integration/risks/study notes:** Used in `Devices.Scsi`. Risk: string keys for numeric LUNs may cause formatting inconsistencies. Study canonical key encoding.

### `security_settings.go`
- **Purpose:** VM security feature toggles.
- **Important symbols/config:** `EnableTpm`, `Isolation *IsolationSettings`.
- **Dependencies/integration/risks/study notes:** Nested in `VirtualMachine.SecuritySettings`. Risk: enabling TPM/isolation without guest support can block boot. Study required firmware/OS prereqs.

### `service_properties.go`
- **Purpose:** Generic service property query result wrapper.
- **Important symbols/config:** `Properties []json.RawMessage` (manual change from `[]interface{}`).
- **Dependencies/integration/risks/study notes:** Depends on `encoding/json`; improves deferred decoding ergonomics. Risk: caller must decode each entry correctly. Study property-index/type mapping discipline.

### `shared_memory_configuration.go`
- **Purpose:** Shared memory region config root.
- **Important symbols/config:** `Regions []SharedMemoryRegion`.
- **Dependencies/integration/risks/study notes:** Used in `Devices.SharedMemory`. Risk: overlapping/invalid regions. Study guest visibility flags.

### `shared_memory_region.go`
- **Purpose:** Defines one shared memory segment.
- **Important symbols/config:** section name, offset, length, guest write, hidden flags.
- **Dependencies/integration/risks/study notes:** Configuration-time model. Risk: `int32` offsets/lengths and unsafe writable mappings. Study section naming and alignment constraints.

### `shared_memory_region_info.go`
- **Purpose:** Runtime mapping info for shared region.
- **Important symbols/config:** `SectionName`, `GuestPhysicalAddress`.
- **Dependencies/integration/risks/study notes:** Returned in `Properties.SharedMemoryRegionInfo`. Risk: `int32` GPA may be narrow. Study architecture-dependent address width.

### `silo_properties.go`
- **Purpose:** Windows silo job metadata.
- **Important symbols/config:** `Enabled`, `JobName`.
- **Dependencies/integration/risks/study notes:** Informational property surface. Risk low; study when this is populated for non-silo containers.

### `statistics.go`
- **Purpose:** Runtime statistics snapshot for compute system.
- **Important symbols/config:** timestamps/uptime plus processor/memory/storage substats.
- **Dependencies/integration/risks/study notes:** Returned via `Properties.Statistics`. Risk: mixed clock sources (host vs guest) for timestamps. Study correlation with external metrics.

### `storage.go`
- **Purpose:** Container layered storage definition + QoS.
- **Important symbols/config:** parent `Layers`, scratch `Path`, optional `QoS`.
- **Dependencies/integration/risks/study notes:** Core part of `Container.Storage`. Risk: bad layer ordering/path trust leads to mount failures. Study required parent chain invariants.

### `storage_qo_s.go`
- **Purpose:** Storage IOPS/bandwidth caps.
- **Important symbols/config:** `IopsMaximum`, `BandwidthMaximum` (`int32`).
- **Dependencies/integration/risks/study notes:** Used in container and VM settings. Risk: unit ambiguity and host enforcement differences. Study cap granularity.

### `storage_stats.go`
- **Purpose:** Runtime storage IO counters.
- **Important symbols/config:** normalized read/write counts and bytes.
- **Dependencies/integration/risks/study notes:** In `Statistics.Storage`. Risk: normalized count meaning unclear. Study definition of normalization factor.

### `system_time.go`
- **Purpose:** Windows-style broken-down time structure.
- **Important symbols/config:** year/month/day/time/millisecond fields.
- **Dependencies/integration/risks/study notes:** Used by timezone config. Risk: invalid date combinations not prevented. Study conversion rules with DST data.

### `time_zone_information.go`
- **Purpose:** Time zone and DST transition config.
- **Important symbols/config:** bias values, standard/daylight names and `SystemTime` transitions.
- **Dependencies/integration/risks/study notes:** Likely VM guest time settings surface. Risk: bad DST entries causing guest clock drift. Study expected Windows TZ format.

### `topology.go`
- **Purpose:** VM compute topology aggregate.
- **Important symbols/config:** `Memory *VirtualMachineMemory`, `Processor *VirtualMachineProcessor`, `Numa *Numa`.
- **Dependencies/integration/risks/study notes:** Embedded in `VirtualMachine.ComputeTopology`. Risk: cross-field inconsistency (counts/NUMA). Study validation order and defaults.

### `uefi.go`
- **Purpose:** UEFI firmware and secure boot config.
- **Important symbols/config:** debugger toggle, secure boot template fields, `BootThis`, console mode.
- **Dependencies/integration/risks/study notes:** Under `Chipset.Uefi`. Risk: conflicting secure boot template fields and debug exposure. Study precedence between template ID and apply template string.

### `uefi_boot_entry.go`
- **Purpose:** Single explicit UEFI boot target entry.
- **Important symbols/config:** device type/path, disk number, optional data, VMBFS root path.
- **Dependencies/integration/risks/study notes:** Used by `Uefi.BootThis`. Risk: incorrect device path bricks boot path. Study valid combinations by boot medium type.

### `version.go`
- **Purpose:** Generic schema/version tuple.
- **Important symbols/config:** `Major`, `Minor`.
- **Dependencies/integration/risks/study notes:** Widely reused (`ComputeSystem`, `VirtualMachine`, etc.). Risk: callers assuming exact equality rather than range semantics. Study compatibility rule comments in `GuestConnectionInfo`.

### `video_monitor.go`
- **Purpose:** Virtual display settings.
- **Important symbols/config:** horizontal/vertical resolution, optional RDP connection options.
- **Dependencies/integration/risks/study notes:** Used in `Devices.VideoMonitor`. Risk: unsupported resolutions and access misconfiguration. Study negotiated defaults when unset.

### `virtual_machine.go`
- **Purpose:** Primary VM creation/configuration object.
- **Important symbols/config:** version, reset behavior, chipset/topology/devices/state/registry/qos/debug/guest connection/security.
- **Dependencies/integration/risks/study notes:** Core payload in `ComputeSystem.VirtualMachine`. Risk: high complexity with many optional/versioned features; invalid combos can fail late. Study minimal viable config and progressive feature enabling.

### `virtual_machine_memory.go`
- **Purpose:** Detailed VM memory configuration.
- **Important symbols/config:** size/backing/overcommit/hints/deferred commit/MMIO gaps/SLIT type.
- **Dependencies/integration/risks/study notes:** Part of `Topology.Memory`. Risk: bad MMIO sizing breaks device assignment; advanced hint flags guest-dependent. Study defaults for each guest OS type.

### `virtual_machine_processor.go`
- **Purpose:** Detailed VM vCPU scheduling configuration.
- **Important symbols/config:** count/limit/weight/reservation plus CPU group and NUMA processor settings.
- **Dependencies/integration/risks/study notes:** Part of `Topology.Processor`. Risk: contradictory scheduler fields and group constraints. Study conversion of limits to host scheduler units.

### `virtual_node_info.go`
- **Purpose:** Runtime virtual-node stats mapping.
- **Important symbols/config:** virtual node index, physical node number, VP count, memory pages.
- **Dependencies/integration/risks/study notes:** Used in VM memory info responses. Risk: `int32` page counts on large systems. Study whether values are snapshots or cumulative.

### `virtual_p_mem_controller.go`
- **Purpose:** VM persistent memory controller config.
- **Important symbols/config:** device map, max device count/size, backing type string.
- **Dependencies/integration/risks/study notes:** Under `Devices.VirtualPMem`. Risk: backing string not strongly typed; capacity mismatches. Study supported backing values and image formats.

### `virtual_p_mem_device.go`
- **Purpose:** One vPMEM device mapping.
- **Important symbols/config:** `HostPath`, `ReadOnly`, `ImageFormat`.
- **Dependencies/integration/risks/study notes:** Used in vPMEM controller map. Risk: host path trust and format mismatch. Study supported image formats by build.

### `virtual_p_mem_mapping.go`
- **Purpose:** Lightweight PMEM mapping descriptor (v2.4).
- **Important symbols/config:** `HostPath`, `ImageFormat`.
- **Dependencies/integration/risks/study notes:** Likely used in modify/query flows. Risk low; study relation to full `VirtualPMemDevice`.

### `virtual_pci_device.go`
- **Purpose:** Virtual PCI device container.
- **Important symbols/config:** `Functions []VirtualPciFunction`, experimental `PropagateNumaAffinity`.
- **Dependencies/integration/risks/study notes:** Stored in `Devices.VirtualPci`; includes pre-release warning and unconventional tags. Risk: schema instability and JSON tag oddities. Study upstream issues/PRs around these fields.

### `virtual_pci_function.go`
- **Purpose:** One virtual PCI function assignment.
- **Important symbols/config:** `DeviceInstancePath`, `VirtualFunction`.
- **Dependencies/integration/risks/study notes:** Nested in `VirtualPciDevice.Functions`. Risk: pre-release behavior and function index validity. Study SR-IOV function allocation rules.

### `virtual_slit_type.go`
- **Purpose:** Enum controlling virtual SLIT exposure.
- **Important symbols/config:** `None`, `Firmware`, `Measured`, `FirmwareFallbackMeasured`.
- **Dependencies/integration/risks/study notes:** Referenced by `VirtualMachineMemory.SlitType`. Risk: typo in comment (“ne”) indicates generated roughness; behavior may vary by host build. Study performance implications of each mode.

### `virtual_smb.go`
- **Purpose:** VSMB sharing root settings.
- **Important symbols/config:** `Shares []VirtualSmbShare`, `DirectFileMappingInMB`.
- **Dependencies/integration/risks/study notes:** Used in `Devices.VirtualSmb`. Risk: direct mapping size tuning affects memory/perf and security. Study recommended thresholds.

### `virtual_smb_share.go`
- **Purpose:** One VSMB share definition.
- **Important symbols/config:** name/path/allowed files/options.
- **Dependencies/integration/risks/study notes:** Nested under `VirtualSmb`. Risk: overbroad share paths or weak restriction options. Study allowed-files behavior with `RestrictFileAccess`.

### `virtual_smb_share_options.go`
- **Purpose:** Fine-grained VSMB share behavior/security/perf flags.
- **Important symbols/config:** many booleans for cache/oplocks/locks/identity/directmap/dirnotify/single-file mapping, etc.
- **Dependencies/integration/risks/study notes:** Attached to each VSMB share. Risk: many mutually interacting flags; hard to reason about effective behavior. Study a tested option profile matrix.

### `vm_memory.go`
- **Purpose:** VM memory runtime state/capacity report.
- **Important symbols/config:** available/reserved/assigned memory, balancing/SLP/DM operation flags.
- **Dependencies/integration/risks/study notes:** Used in `MemoryInformationForVm.VirtualMachineMemory`. Risk: mixed units (`int32`/`uint64`) and dynamic memory timing. Study update cadence.

### `vm_processor_limits.go`
- **Purpose:** Payload for modifying VM processor scheduling/frequency limits.
- **Important symbols/config:** `Limit`, `Weight`, `Reservation`, `MaximumFrequencyMHz`.
- **Dependencies/integration/risks/study notes:** Used in VM modify operations. Risk: invalid combinations (reservation > limit) and hardware-dependent frequency caps. Study validation order/server errors.

### `windows_crash_reporting.go`
- **Purpose:** Guest Windows crash dump policy.
- **Important symbols/config:** dump file path, max size, dump type.
- **Dependencies/integration/risks/study notes:** Wrapped by `GuestCrashReporting.WindowsCrashSettings`. Risk: sensitive dump storage and disk exhaustion. Study acceptable dump type strings and limits.

