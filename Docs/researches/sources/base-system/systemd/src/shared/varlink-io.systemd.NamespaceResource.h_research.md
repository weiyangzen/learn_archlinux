# Research: sources/base-system/systemd/src/shared/varlink-io.systemd.NamespaceResource.h

Source group: `group-008826-a4809c9d7f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/varlink-idl-common.c`
- **Purpose / role:** Defines reusable Varlink IDL building blocks shared by many `io.systemd.*` interfaces (timestamps, process IDs, resource limits, exec-related enums/structs).
- **Key symbols:** `Timestamp`, `ProcessId`, `RateLimit`, `ResourceLimit(Table)`, `ExecCommand`, `ExecCommandStatus`, `ExecOutputType`, `CGroupPressureWatch`, `ManagedOOMMode`, `OOMPolicy`, `EmergencyAction`.
- **Dependencies:** `sd-varlink-idl.h` macros generate exported `vl_type_*` symbols consumed by other interface units.
- **Risks / study notes:** Schema drift is high impact since these are cross-interface primitives; nullability semantics (e.g., “unset means infinity/default”) must stay consistent with runtime code.

### `sources/base-system/systemd/src/shared/varlink-idl-common.h`
- **Purpose / role:** Public declarations for shared `vl_type_*` symbols from `varlink-idl-common.c`.
- **Key symbols:** `extern const sd_varlink_symbol vl_type_*` for all common structs/enums.
- **Dependencies:** Included by other interface definition `.c` files.
- **Risks / study notes:** Header/source mismatch would break link-time symbol resolution; this is the contract surface for shared type reuse.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.AskPassword.c`
- **Purpose / role:** Defines `io.systemd.AskPassword` interface for interactive or cached password retrieval.
- **Key symbols:** `EchoMode` enum, `Ask` method (timeouts, cache behavior, polkit, multi-password output), errors `NoPasswordAvailable`, `TimeoutReached`.
- **Dependencies:** `bus-polkit.h` (`VARLINK_DEFINE_POLKIT_INPUT`), varlink IDL macros.
- **Risks / study notes:** Timeout semantics combine relative/absolute clocks; callers must handle cache-only mode (`0`) and streaming/agent availability behavior carefully.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.AskPassword.h`
- **Purpose / role:** Exports `vl_interface_io_systemd_AskPassword`.
- **Key symbols:** Interface extern only.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Minimal; integration anchor for server/client registration.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.BootControl.c`
- **Purpose / role:** Defines `io.systemd.BootControl` APIs for listing and manipulating boot entries and firmware reboot flag.
- **Key symbols:** `BootEntryType/Source`, `BootEntry(Addon/ExtraFile)` structs, methods `ListBootEntries`, `Set/GetRebootToFirmware`, `Install`, `Unlink`, `Link`, and multiple boot-related errors.
- **Dependencies:** Varlink macros; file-descriptor-index patterns for passing open FDs; no explicit polkit macro in this file.
- **Risks / study notes:** Rich schema with many nullable fields and flags; FD index correctness and boot-token selection are critical; `REQUIRES_MORE` list semantics require iterative client handling.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.BootControl.h`
- **Purpose / role:** Exports selected type symbols and `vl_interface_io_systemd_BootControl`.
- **Key symbols:** `vl_type_BootEntryType`, `vl_type_BootEntrySource`, interface extern.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Keep exported subset aligned with actual cross-file reuse needs.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Credentials.c`
- **Purpose / role:** Defines `io.systemd.Credentials` encryption/decryption API for service credentials.
- **Key symbols:** `Scope`, `WithKey` enums; methods `Encrypt`, `Decrypt`; errors for format/name/time/scope/TPM/null-key conditions.
- **Dependencies:** `bus-polkit.h`; base64 payload conventions; TPM/host key policy encoded in enums.
- **Risks / study notes:** Security-sensitive interface; caller must obey mutually-exclusive input rules (`text` vs `data`) and understand null-key safety/TPM lockout failure modes.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Credentials.h`
- **Purpose / role:** Exports `vl_interface_io_systemd_Credentials`.
- **Key symbols:** Interface extern only.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin declaration layer.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.FactoryReset.c`
- **Purpose / role:** Defines status-query interface `io.systemd.FactoryReset`.
- **Key symbols:** `FactoryResetMode` enum, methods `GetFactoryResetMode`, `CanRequestFactoryReset`.
- **Dependencies:** Varlink IDL macros.
- **Risks / study notes:** Semantics are status-only here; actual reset triggering is elsewhere (comments mention target invocation capability).

### `sources/base-system/systemd/src/shared/varlink-io.systemd.FactoryReset.h`
- **Purpose / role:** Exports factory reset interface symbol.
- **Key symbols:** `vl_interface_io_systemd_FactoryReset`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** None beyond symbol consistency.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Hostname.c`
- **Purpose / role:** Defines `io.systemd.Hostname.Describe` with broad host/OS/hardware identity metadata.
- **Key symbols:** Single `Describe` method with many outputs (hostnames, kernel, OS names, release data, hardware/firmware IDs, `MachineID`, `BootID`, etc.).
- **Dependencies:** `bus-polkit.h`; raw string/int fields rather than many nested structs.
- **Risks / study notes:** Large output schema may evolve; clients should treat many fields as optional/nullable.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Hostname.h`
- **Purpose / role:** Exports hostname interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Hostname`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Import.c`
- **Purpose / role:** Defines image import/pull transfer API `io.systemd.Import`.
- **Key symbols:** `ImageClass`, `RemoteType`, `TransferType`, `ImageVerify`, `LogMessage`; methods `ListTransfers`, `Pull` (streamed progress/log/id), errors for in-progress/cancel/fail/no-transfers.
- **Dependencies:** `bus-polkit.h`; `SUPPORTS_MORE`/`REQUIRES_MORE` streaming patterns.
- **Risks / study notes:** Progress + log multiplexing requires robust client event loop; verify mode defaults are security-relevant.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Import.h`
- **Purpose / role:** Exports import interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Import`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Minimal.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.InstanceMetadata.c`
- **Purpose / role:** Defines cloud IMDS access API `io.systemd.InstanceMetadata`.
- **Key symbols:** `WellKnown` enum; methods `Get` (key/wellKnown/network/cache/timeout controls) and `GetVendorInfo`; IMDS error taxonomy.
- **Dependencies:** `bus-polkit.h`; base64 output for arbitrary metadata bytes.
- **Risks / study notes:** Network-dependent and cloud-vendor-specific behavior; clients must distinguish “not available” vs “not supported” vs transient communication timeout failures.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.InstanceMetadata.h`
- **Purpose / role:** Exports instance metadata interface symbol.
- **Key symbols:** `vl_interface_io_systemd_InstanceMetadata`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Job.c`
- **Purpose / role:** Defines `io.systemd.Job` management interface for queued manager jobs.
- **Key symbols:** Enums `JobType/State/Result`; struct `Job`; methods `List` (supports-more filters), `Cancel`, `ClearAll`; error `NoSuchJob`.
- **Dependencies:** Comments require sync with core tables (`src/core/job.c`); macro `VARLINK_DEFINE_JOB_FIELDS` keeps input/output schema aligned.
- **Risks / study notes:** Enum drift against core tables is a correctness hazard; clients should rely on nullable `Result` only in finished state.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Job.h`
- **Purpose / role:** Exports job type symbols and interface symbol.
- **Key symbols:** `vl_type_JobType`, `vl_type_JobState`, `vl_type_JobResult`, `vl_type_Job`, `vl_interface_io_systemd_Job`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Public ABI declarations for job metadata.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Journal.c`
- **Purpose / role:** Defines `io.systemd.Journal` control operations (sync/rotate/flush/relinquish).
- **Key symbols:** Methods `Synchronize`, `Rotate`, `FlushToVar`, `RelinquishVar`; error `NotSupportedByNamespaces`.
- **Dependencies:** Varlink macros only.
- **Risks / study notes:** Namespace-aware limitations exposed explicitly; callers should handle unsupported operations in namespaced journal instances.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Journal.h`
- **Purpose / role:** Exports journal control interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Journal`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.JournalAccess.c`
- **Purpose / role:** Defines `io.systemd.JournalAccess` read API for filtered journal entry retrieval.
- **Key symbols:** `GetEntries` method (`REQUIRES_MORE`) with unit/userUnit/namespace/priority/limit filters and JSON object output; errors `NoMatches`, `NoEntries`.
- **Dependencies:** Varlink macros; output aligns with `journalctl --output=json` format.
- **Risks / study notes:** Potentially large result sets; caller should manage streaming and cap/limit behavior.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.JournalAccess.h`
- **Purpose / role:** Exports journal read interface symbol.
- **Key symbols:** `vl_interface_io_systemd_JournalAccess`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Login.c`
- **Purpose / role:** Defines `io.systemd.Login` session creation/release API.
- **Key symbols:** `SessionType`, `SessionClass`; methods `CreateSession`, `ReleaseSession`; errors around seats/VT/session limits/pidfd.
- **Dependencies:** `varlink-idl-common.h` (`ProcessId`), varlink macros.
- **Risks / study notes:** Complex policy/seat/VT constraints; comments indicate strict self-release behavior and pidfd robustness expectations.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Login.h`
- **Purpose / role:** Exports login interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Login`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Machine.c`
- **Purpose / role:** Defines broad `io.systemd.Machine` API for machine registration, lifecycle, signaling, metadata, TTY open, UID/GID mapping, bind/copy, root FD access.
- **Key symbols:** Enums `MachineClass`, `KillWhom`, `AcquireMetadata`, `MachineOpenMode`; struct `Address`; methods `Register/Unregister/Terminate/Kill/List/Open/MapFrom/MapTo/BindMount/CopyFrom/CopyTo/OpenRootDirectory`; many machine errors.
- **Dependencies:** `bus-polkit.h`, shared `ProcessId`/`Timestamp` from common IDL.
- **Risks / study notes:** Large privileged surface with FD passing and path operations; input disambiguation (`name` vs `pid`, integer PID vs `ProcessId`) is critical for safe callers.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Machine.h`
- **Purpose / role:** Exports machine interface and selected enum symbols.
- **Key symbols:** `vl_interface_io_systemd_Machine`, `vl_type_MachineClass`, `vl_type_KillWhom`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Ensure exported types match cross-interface usage.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MachineImage.c`
- **Purpose / role:** Defines `io.systemd.MachineImage` API for image inventory and management.
- **Key symbols:** `AcquireMetadata`, `CleanPoolMode`; methods `List`, `Update`, `Clone`, `Remove`, `SetPoolLimit`, `CleanPool`; errors `NoSuchImage`, `TooManyOperations`, `NotSupported`.
- **Dependencies:** `bus-polkit.h`; uses streaming for list/cleanup.
- **Risks / study notes:** Naming/comments include small typos (“vendon”); client should treat metadata fields as optional and operations as potentially asynchronous/limited.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MachineImage.h`
- **Purpose / role:** Exports machine image interface symbol.
- **Key symbols:** `vl_interface_io_systemd_MachineImage`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MachineInstance.c`
- **Purpose / role:** Defines per-instance machine backend control interface `io.systemd.MachineInstance`.
- **Key symbols:** Lifecycle methods (`Terminate/PowerOff/Reboot/Pause/Resume`), `Describe`, `SubscribeEvents`, storage attach/detach/replace methods, backend/storage errors.
- **Dependencies:** Varlink macros; FD index for storage passing.
- **Risks / study notes:** Backend-specific `config` means compatibility variance; streaming event subscription requires long-lived client handling.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MachineInstance.h`
- **Purpose / role:** Exports machine-instance interface symbol.
- **Key symbols:** `vl_interface_io_systemd_MachineInstance`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.ManagedOOM.c`
- **Purpose / role:** Defines PID1-side `io.systemd.ManagedOOM` subscription API for managed OOM cgroups.
- **Key symbols:** Method `SubscribeManagedOOMCGroups` (`SUPPORTS_MORE`) returning `ControlGroup[]`, error `SubscriptionTaken`.
- **Dependencies:** `varlink-idl-common.h` (`ManagedOOMMode`) and `varlink-io.systemd.oom.h` (`ControlGroup` type); explicit note about reversed client/server roles vs `io.systemd.oom`.
- **Risks / study notes:** Subscription exclusivity is explicit; understand role inversion to avoid integration confusion.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.ManagedOOM.h`
- **Purpose / role:** Exports managed OOM interface symbol.
- **Key symbols:** `vl_interface_io_systemd_ManagedOOM`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Manager.c`
- **Purpose / role:** Defines `io.systemd.Manager` interface exposing manager config/runtime description and core lifecycle actions.
- **Key symbols:** `LogTarget`, `LogLevelStruct`, large structs `ManagerContext` and `ManagerRuntime`, methods `Describe`, `Reexecute`, `Reload`, `EnqueueMarkedJobs` (streaming), power/reboot/halt/kexec/soft-reboot, error `RateLimitReached`.
- **Dependencies:** Shared common types (`Timestamp`, `RateLimit`, `ResourceLimit*`, `ExecOutputType`, `OOMPolicy`, etc.).
- **Risks / study notes:** Very large schema tied to `systemd-system.conf` settings; field additions likely over time, so clients should be forward-compatible and null-tolerant.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Manager.h`
- **Purpose / role:** Exports manager interface and `LogTarget` symbol.
- **Key symbols:** `vl_interface_io_systemd_Manager`, `vl_type_LogTarget`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin ABI surface.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Metrics.c`
- **Purpose / role:** Defines `io.systemd.Metrics` for metric family discovery and value listing.
- **Key symbols:** `MetricFamilyType` enum; methods `List` and `Describe` (both streaming with `REQUIRES_MORE`); error `NoSuchMetric`.
- **Dependencies:** Uses `SD_VARLINK_ANY` for value polymorphism.
- **Risks / study notes:** Heterogeneous `value` typing requires dynamic decoding by clients; family semantics should be interpreted via `Describe`.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Metrics.h`
- **Purpose / role:** Exports metrics interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Metrics`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MountFileSystem.c`
- **Purpose / role:** Defines unprivileged mount/delegation API `io.systemd.MountFileSystem`.
- **Key symbols:** `PartitionDesignator`, `PartitionInfo`, `MountMapMode`; methods `MountImage`, `MountDirectory`, `MakeDirectory`; errors for image policy/verity/root partition/FD flag issues.
- **Dependencies:** `bus-polkit.h`; heavy FD-based contract, image policy strings, dm-verity parameters.
- **Risks / study notes:** Security-sensitive boundary (mount options + namespace assignment); strict FD flag requirements and mutually-related verity inputs demand careful caller validation.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MountFileSystem.h`
- **Purpose / role:** Exports mount filesystem interface and partition designator type symbol.
- **Key symbols:** `vl_type_PartitionDesignator`, `vl_interface_io_systemd_MountFileSystem`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Keep type export aligned with external consumers.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MuteConsole.c`
- **Purpose / role:** Defines temporary console muting API `io.systemd.MuteConsole`.
- **Key symbols:** Streaming `Mute` method with optional `kernel`/`pid1` booleans.
- **Dependencies:** Varlink macros only.
- **Risks / study notes:** `REQUIRES_MORE` suggests stateful/long-lived muting workflow; callers should understand default true behavior when fields omitted.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.MuteConsole.h`
- **Purpose / role:** Exports mute console interface symbol.
- **Key symbols:** `vl_interface_io_systemd_MuteConsole`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.NamespaceResource.c`
- **Purpose / role:** Defines `io.systemd.NamespaceResource` for user namespace range allocation and delegated resources (mount/cgroup/network).
- **Key symbols:** `AllocateUserRangeType`; methods `AllocateUserRange`, `RegisterUserNamespace`, `AddMountToUserNamespace`, `AddControlGroupToUserNamespace`, `AddNetworkToUserNamespace`; extensive delegation-related errors.
- **Dependencies:** Varlink macros; FD contracts for namespace/cgroup/network objects.
- **Risks / study notes:** UID/GID range management and delegation limits are safety-critical; name-mangling and range exhaustion errors must be first-class in clients.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.NamespaceResource.h`
- **Purpose / role:** Exports namespace resource interface symbol.
- **Key symbols:** `vl_interface_io_systemd_NamespaceResource`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Network.Link.c`
- **Purpose / role:** Defines per-link operational API `io.systemd.Network.Link`.
- **Key symbols:** Shared interface selector inputs (`InterfaceIndex`/`InterfaceName`), methods `Describe`, `Up`, `Down`, `Renew`, `ForceRenew`, `Reconfigure`, error `InterfaceUnmanaged`.
- **Dependencies:** `bus-polkit.h`, plus many types imported from `varlink-io.systemd.Network.h`.
- **Risks / study notes:** Caller must ensure index/name match when both supplied; permissions required for mutating operations.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Network.Link.h`
- **Purpose / role:** Exports network-link interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Network_Link`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Network.c`
- **Purpose / role:** Defines core `io.systemd.Network` data model and methods for global network state/introspection.
- **Key symbols:** Major enums (`LinkState`, `LinkAddressState`, `LinkOnlineState`, etc.), many structs (`Route`, `Interface`, `DNS`, `DHCP*`, `LLDP*`, `RoutingPolicyRule`, etc.), methods `Describe`, `GetStates`, `GetNamespaceId`, `GetLLDPNeighbors`, `SetPersistentStorage`, errors `AlreadyReloading`, `StorageReadOnly`.
- **Dependencies:** Varlink macros; helper macro emits binary+string IP representations for many fields.
- **Risks / study notes:** Very broad schema with mixed raw/binary and human-readable fields; some fields are deliberately `OBJECT` due to type-system limitations (documented FIXME), so clients need flexible parsers.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Network.h`
- **Purpose / role:** Exports `io.systemd.Network` interface and many type symbols reused by sibling interfaces (`Network.Link` etc.).
- **Key symbols:** Long list of `vl_type_*` externs for network domain structs/enums.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Central declaration hub; missing symbol export would break cross-file type reuse.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.PCRExtend.c`
- **Purpose / role:** Defines TPM measurement API `io.systemd.PCRExtend`.
- **Key symbols:** `EventType` enum, `Extend` method (`pcr` xor `nvpcr`, `text` xor `data`), error `NoSuchNvPCR`.
- **Dependencies:** Varlink macros; base64 for binary payload.
- **Risks / study notes:** Input exclusivity constraints are strict and security-relevant; event type mostly for userspace log context.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.PCRExtend.h`
- **Purpose / role:** Exports PCR extend interface symbol.
- **Key symbols:** `vl_interface_io_systemd_PCRExtend`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.PCRLock.c`
- **Purpose / role:** Defines `io.systemd.PCRLock` management API (event log streaming + policy creation/removal).
- **Key symbols:** Methods `ReadEventLog` (`REQUIRES_MORE`), `MakePolicy(force?)`, `RemovePolicy`; error `NoChange`.
- **Dependencies:** Varlink macros.
- **Risks / study notes:** Policy mutation is potentially disruptive; clients should treat `NoChange` as non-fatal idempotent result.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.PCRLock.h`
- **Purpose / role:** Exports PCR lock interface symbol.
- **Key symbols:** `vl_interface_io_systemd_PCRLock`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Repart.c`
- **Purpose / role:** Defines `io.systemd.Repart` API for declarative repartitioning and candidate device listing.
- **Key symbols:** Enums `ProgressPhase`, `EmptyMode`; methods `Run` (supports progress streaming), `ListCandidateDevices`; errors for no devices, conflicting labels, insufficient space, disk too small.
- **Dependencies:** Varlink macros; dry-run vs real-run controlled explicitly.
- **Risks / study notes:** High-impact storage operations; client UX should strongly surface `dryRun`, phase updates, and structured size-related error fields.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Repart.h`
- **Purpose / role:** Exports repart interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Repart`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Resolve.Hook.c`
- **Purpose / role:** Defines pluggable resolver hook interface `io.systemd.Resolve.Hook`.
- **Key symbols:** Structs `Answer`, `Question`; methods `QueryFilter` (possibly streaming filter updates), `ResolveRecord` (multi-question/multi-answer behavior, optional short-circuit via `rcode`).
- **Dependencies:** Reuses `ResourceKey`/`ResourceRecord` from `varlink-io.systemd.Resolve.h`.
- **Risks / study notes:** Hook must handle compound queries atomically (no partial success model); `raw` DNS wire-format base64 is authoritative payload.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Resolve.Hook.h`
- **Purpose / role:** Exports resolve hook interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Resolve_Hook`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Resolve.Monitor.c`
- **Purpose / role:** Defines monitoring/debug interface `io.systemd.Resolve.Monitor` for query streams, cache/state dumps, statistics, DNS config subscription.
- **Key symbols:** Methods `SubscribeQueryResults`, `DumpCache`, `DumpServerState`, `DumpStatistics`, `ResetStatistics`, `SubscribeDNSConfiguration`; helper structs for answer/cache/server/stat payloads.
- **Dependencies:** `bus-polkit.h`; imports many resolver types from `varlink-io.systemd.Resolve.h`.
- **Risks / study notes:** Mixed “first reply readiness” and subsequent event payload semantics in subscriptions require stateful client logic; privileged monitoring calls require polkit flow handling.

### `sources/base-system/systemd/src/shared/varlink-io.systemd.Resolve.Monitor.h`
- **Purpose / role:** Exports resolve monitor interface symbol.
- **Key symbols:** `vl_interface_io_systemd_Resolve_Monitor`.
- **Dependencies:** `sd-varlink-idl.h`.
- **Risks / study notes:** Thin.

