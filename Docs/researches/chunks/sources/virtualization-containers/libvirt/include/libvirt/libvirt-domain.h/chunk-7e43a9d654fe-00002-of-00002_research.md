## CHUNK Notes: `sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h` (bytes 262144-297923)

### Purpose
This chunk is the late/public-API portion of `libvirt-domain.h`, defining domain-management interfaces for guest interaction, lifecycle controls, launch security, backup, telemetry, and newer event IDs. It is mostly ABI-stable declarations (enums, macros, structs, function prototypes) rather than implementation.

### Important Symbols and Configuration
- `virDomainEventID` tail adds newer events: memory failure, memory device size change, NIC MAC change, vCPU removed, channel lifecycle; sentinel `VIR_DOMAIN_EVENT_ID_LAST` under `VIR_ENUM_SENTINELS`.
- Event registration API: `virConnectDomainEventRegisterAny`, `virConnectDomainEventDeregisterAny`.
- Console/channel/graphics access flags and calls:
  - `virDomainConsoleFlags`, `virDomainOpenConsole`
  - `virDomainChannelFlags`, `virDomainOpenChannel`
  - `virDomainOpenGraphicsFlags`, `virDomainOpenGraphics`, `virDomainOpenGraphicsFD`
- Guest FS/time APIs: `virDomainFSTrim`, `virDomainFSFreeze`, `virDomainFSThaw`, `virDomainGetFSInfo`, `virDomainGetTime`, `virDomainSetTime`.
- Back-compat typed parameter aliases:
  - `virSchedParameterType`, `virBlkioParameterType`, `virMemoryParameterType`
  - macros mapping to `virTypedParameter*` (`_vir...Parameter`, `...FIELD_LENGTH`).
- Guest interface info:
  - `virDomainInterfaceAddressesSource`
  - structs `virDomainInterfaceIPAddress`, `virDomainInterface`
  - `virDomainInterfaceAddresses`, `virDomainInterfaceFree`.
- Domain control additions: `virDomainSetUserPassword`, `virDomainRename`, guest vCPU setters/getters, `virDomainSetBlockThreshold`.
- Lifecycle policy enums and API: `virDomainLifecycle`, `virDomainLifecycleAction`, `virDomainSetLifecycleAction`.
- Launch security (SEV/SEV-SNP) typed-parameter keys:
  - measurement/API/build/policy/secret-related `#define` keys
  - `virDomainGetLaunchSecurityInfo`, `virDomainSetLaunchSecurityState`.
- Guest info schema keys (`VIR_DOMAIN_GUEST_INFO_*`) for users/OS/timezone/hostname/fs/disks/interfaces/load; retrieval via `virDomainGetGuestInfo` with `virDomainGuestInfoTypes` bitmask.
- Operational/observability APIs:
  - agent timeout (`virDomainAgentSetResponseTimeout`)
  - backup begin/XML (`virDomainBackupBegin`, `virDomainBackupGetXMLDesc`)
  - SSH key management (`virDomainAuthorizedSSHKeysGet/Set`)
  - messages (`virDomainMessageType`, `virDomainGetMessages`)
  - dirty-rate measurement (`virDomainDirtyRateStatus`, `virDomainDirtyRateCalcFlags`, `virDomainStartDirtyRateCalc`)
  - FD association (`virDomainFDAssociate`)
  - graphics reload (`virDomainGraphicsReloadType`, `virDomainGraphicsReload`)
  - throttle groups (`virDomainSetThrottleGroup`, `virDomainDelThrottleGroup`).

### Dependencies
- Heavy dependence on core libvirt opaque types and typed-parameter subsystem:
  - `virDomainPtr`, `virConnectPtr`, `virStreamPtr`, `virTypedParameterPtr`, `virFreeCallback`.
- ABI/versioning conventions embedded via `Since:` comments and sentinel guards.
- Many APIs assume guest-agent or hypervisor support (implied by API shape and info-source enums), not guaranteed by declaration alone.

### Integration Role
- Acts as the contract layer consumed by libvirt clients (C bindings and higher-level language bindings).
- Encodes extensible “key/value typed parameter” protocols for advanced features (launch security, guest info, throttle groups), enabling forward-compatible feature growth without changing function signatures.
- Bridges host-side domain control with in-guest introspection and maintenance workflows.

### Risks and Edge Cases
- Feature availability/version drift: newer enums/flags/keys can compile but fail at runtime on older daemons/hypervisors.
- Typed-parameter key construction is error-prone (prefix/suffix concatenation and index formatting for guest info trees).
- Security-sensitive APIs (`SetUserPassword`, SEV secret injection, SSH key management, FD association seclabel flags) require strict caller hygiene and privilege handling.
- Backward-compat aliases may confuse new code; mixing legacy and preferred typed-parameter names can reduce clarity.
- Event ID growth means consumers must not hardcode terminal values unless handling `..._LAST` carefully.

### Study Notes
- Treat this chunk as a capability map: group APIs by domain eventing, guest-agent introspection, launch security, backup, and QoS.
- Prefer `virTypedParameter` mental model first; legacy `vir*Parameter` typedefs here are compatibility veneers.
- For guest info macros, document an internal helper for building parameter names to avoid string-format bugs.
- Cross-check runtime support paths in corresponding libvirt driver/daemon docs before relying on these declarations alone.
