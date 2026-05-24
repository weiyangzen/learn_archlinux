# Research: sources/base-system/dbus/doc/dbus-specification.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/dbus/doc/dbus-specification.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/dbus/doc/dbus-specification.xml/chunk-fec26de373e6-00001-of-00002_research.md` |
| 2 | 262144-348626 | `Docs/researches/chunks/sources/base-system/dbus/doc/dbus-specification.xml/chunk-fec26de373e6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fec26de373e6-00001-of-00002`

# Chunk Research Report

## Scope
- Source: `sources/base-system/dbus/doc/dbus-specification.xml`
- Chunk: `chunk-fec26de373e6-00001-of-00002`
- Byte range analyzed: `0-262144`
- Decoded chunk size: `262086` bytes, `5944` lines
- Coverage boundary: starts at XML prolog and ends in `org.freedesktop.DBus.Hello` section mid-paragraph (`<para>` starts but is incomplete).

## High-Level Contents in This Chunk
- Metadata/revision history up to spec version `0.43` (dated `2024-10-29`).
- Protocol fundamentals:
  - Type system and marshalling rules
  - Message wire format, header fields, name rules, message types
  - Authentication protocol (SASL profile + state machines)
  - Address syntax and transports (`unix`, `launchd`, `systemd`, `tcp`, `nonce-tcp`, `unixexec`, `autolaunch`)
- Standard interfaces:
  - `org.freedesktop.DBus.Peer`
  - `org.freedesktop.DBus.Introspectable`
  - `org.freedesktop.DBus.Properties`
  - `org.freedesktop.DBus.ObjectManager`
- Introspection XML format and annotations
- Message bus behavior:
  - naming and routing
  - match rules and eavesdropping behavior
  - activation (.service files, systemd integration, AppArmor mediation)
  - well-known bus instances (session/system bus)
  - beginning of `org.freedesktop.DBus` bus interface (`Hello` only in this chunk)

## Visible APIs

### Core protocol/type APIs (spec-level)
- Type signatures are ASCII type-code sequences, no inline type tags in body payloads.
- Core type categories and constraints visible:
  - Fixed basic types (`BYTE`, `BOOLEAN`, `INT16/32/64`, `UINT16/32/64`, `DOUBLE`, `UNIX_FD`)
  - String-like basic types (`STRING`, `OBJECT_PATH`, `SIGNATURE`) with UTF-8 and NUL-termination rules
  - Containers (`ARRAY`, `STRUCT`, `VARIANT`, `DICT_ENTRY`) with nesting/shape constraints
- `DICT_ENTRY` constraints:
  - only valid as array element
  - exactly two fields
  - key must be a basic type
- Signature constraints visible:
  - max signature length 255
  - max container depth 32 arrays + 32 structs (total recursion depth 64)

### Message header/message APIs
- Header signature: `"yyyyuua(yv)"`.
- Message type enum: `INVALID(0)`, `METHOD_CALL(1)`, `METHOD_RETURN(2)`, `ERROR(3)`, `SIGNAL(4)`.
- Header flags visible:
  - `NO_REPLY_EXPECTED` (`0x1`)
  - `NO_AUTO_START` (`0x2`)
  - `ALLOW_INTERACTIVE_AUTHORIZATION` (`0x4`)
- Header fields visible with codes/types:
  - `PATH(1)`, `INTERFACE(2)`, `MEMBER(3)`, `ERROR_NAME(4)`, `REPLY_SERIAL(5)`, `DESTINATION(6)`, `SENDER(7)`, `SIGNATURE(8)`, `UNIX_FDS(9)`
- Max message size visible: `128 MiB` (`2^27` bytes).

### Authentication protocol command API
Client-to-server commands:
- `AUTH [mechanism] [initial-response]`
- `CANCEL`
- `BEGIN`
- `DATA <hex>`
- `ERROR [text]`
- `NEGOTIATE_UNIX_FD`

Server-to-client commands:
- `REJECTED [mechanisms...]`
- `OK <GUID>`
- `DATA <hex>`
- `ERROR [text]`
- `AGREE_UNIX_FD`

Extension convention:
- unofficial commands must start with `EXTENSION_`.

### Standard interface APIs
- `org.freedesktop.DBus.Peer`
  - `Ping()`
  - `GetMachineId(out STRING machine_uuid)`
- `org.freedesktop.DBus.Introspectable`
  - `Introspect(out STRING xml_data)`
- `org.freedesktop.DBus.Properties`
  - `Get(in STRING interface_name, in STRING property_name, out VARIANT value)`
  - `Set(in STRING interface_name, in STRING property_name, in VARIANT value)`
  - `GetAll(in STRING interface_name, out ARRAY<DICT_ENTRY<STRING,VARIANT>> props)`
  - signal `PropertiesChanged(STRING interface_name, ARRAY<DICT_ENTRY<STRING,VARIANT>> changed_properties, ARRAY<STRING> invalidated_properties)`
- `org.freedesktop.DBus.ObjectManager`
  - `GetManagedObjects(out ARRAY<DICT_ENTRY<OBJPATH,ARRAY<DICT_ENTRY<STRING,ARRAY<DICT_ENTRY<STRING,VARIANT>>>>>> objpath_interfaces_and_properties)`
  - signal `InterfacesAdded(OBJPATH object_path, ARRAY<DICT_ENTRY<STRING,ARRAY<DICT_ENTRY<STRING,VARIANT>>>> interfaces_and_properties)`
  - signal `InterfacesRemoved(OBJPATH object_path, ARRAY<STRING> interfaces)`

### Message-bus interface API visible in this chunk
- Interface root:
  - bus name: `org.freedesktop.DBus`
  - object path: `/org/freedesktop/DBus`
- Method visible in this chunk:
  - `org.freedesktop.DBus.Hello() -> STRING unique_name`
  - Requirement: client must call `Hello` before general message exchange; otherwise bus may disconnect.

## Visible Config/Data Schemas

### Address and transport data model
- Generic address syntax: `transport:key=value,key2=value2` with `%`-escaping rules and optional multiple addresses separated by `;`.
- Special key:
  - `guid=<32-hex UUID>` (historical name is `guid`, not `uuid`).

Transport-specific keys visible:
- `unix:`
  - exactly one of: `path`, `abstract`, `runtime=yes`, `dir`, `tmpdir`
- `launchd:`
  - required: `env`
- `systemd:`
  - no keys
- `tcp:`
  - `host`, `bind`, `port`, `family`
- `nonce-tcp:`
  - `host`, `bind`, `port`, `family`, `noncefile`
- `unixexec:`
  - required: `path`
  - optional: `argv0`, `argv1...`
- `autolaunch:`
  - key: `scope` (Windows-focused semantics such as `*install-path`, `*user`)

### Service activation file schema (.service)
- File extension required: `.service`.
- Required group/key structure:
  - group: `[D-BUS Service]`
  - required keys: `Name`, `Exec`
- System bus on Unix additionally requires key:
  - `User`
- Optional activation-related keys visible:
  - `SystemdService`
  - `AssumedAppArmorLabel`

### Environment variables and runtime metadata
- Bus discovery/selection:
  - `DBUS_SESSION_BUS_ADDRESS`
  - `_DBUS_SESSION_BUS_ADDRESS` (X root window property)
  - `DBUS_SYSTEM_BUS_ADDRESS`
- Activation runtime context:
  - `DBUS_STARTER_ADDRESS`
  - `DBUS_STARTER_BUS_TYPE` (`system` / `session`)
- launchd integration:
  - `DBUS_LAUNCHD_SESSION_BUS_SOCKET`
- X11/X-selection/session file metadata:
  - `_DBUS_SESSION_BUS_PID`, `DBUS_SESSION_BUS_PID`, `DBUS_SESSION_BUS_WINDOWID`

### Service search paths visible
- Session bus recommendation:
  - `$XDG_DATA_DIRS/dbus-1/services`
- System bus default precedence order:
  - `/etc/dbus-1/system-services`
  - `/run/dbus-1/system-services`
  - `/usr/local/share/dbus-1/system-services`
  - `/usr/share/dbus-1/system-services`
  - `/lib/dbus-1/system-services`

## Control Flow and Behavior

### Message lifecycle and reply behavior
- `METHOD_CALL` requires `MEMBER`; `INTERFACE` optional but strongly recommended.
- Reply model:
  - normal reply: `METHOD_RETURN`
  - error reply: `ERROR`
  - correlation via `REPLY_SERIAL`
- `NO_REPLY_EXPECTED` suppresses reply.
- `NO_AUTO_START` suppresses activation-triggering on destination lookup.

### Strictness and extension handling
- Invalid protocol/spec violations should drop connection immediately.
- Defined extension points:
  - unknown auth commands -> `ERROR`
  - unknown message types/header fields -> ignore if well-formed
  - pluggable SASL mechanisms
  - new transport kinds in address system

### Authentication state-machine flow
- Mandatory initial NUL byte before auth text protocol.
- Client and server state machines documented (`WaitingForData`, `WaitingForOK`, `WaitingForReject`, `WaitingForAgreeUnixFD`, server `WaitingForAuth/Data/Begin`).
- `BEGIN` terminates auth protocol and transitions to D-Bus binary message stream.
- Optional post-auth negotiation for Unix FD passing via `NEGOTIATE_UNIX_FD` / `AGREE_UNIX_FD`.

### Message-bus routing flow
- Unicast: `DESTINATION` controls direct delivery regardless of match rules.
- Broadcast signals: no `DESTINATION`, delivered by match rules.
- Unicast signal usage is supported (race-avoidance and privacy use-cases noted).
- Missing `DESTINATION` on method call => interpreted by the bus itself.

### Match rule filtering flow
- Rules are comma-separated key/value predicates with custom quoting/escaping rules.
- Key set in this chunk includes:
  - `type`, `sender`, `interface`, `member`, `path`, `path_namespace`, `destination`, `argN`, `argNpath`, `arg0namespace`, `eavesdrop`
- `eavesdrop='true'` behavior documented and deprecated in favor of `BecomeMonitor`.

### Activation flow
- Auto-start flow:
  - message sent to well-known name without `NO_AUTO_START`
  - daemon resolves service mapping and starts provider
  - message held until start success/failure
- Explicit start path is referenced via `StartServiceByName` (details outside this chunk).
- AppArmor-mediated activation has two-step policy checks (pre-start assumed credentials, post-start real credentials).

### Session/system bus discovery flow
- Session bus:
  - primary env-based lookup
  - optional X root property fallback
  - optional `.dbus/session-bus/` file fallback
  - autolaunch fallback when missing or `autolaunch:`
- System bus:
  - env override, else default socket (`/var/run/...` with `/run/...` note)

## Dependencies and External References (Visible)

### Standards/protocol dependencies
- SASL profile and mechanisms (references to RFC 4422/4505)
- Unicode UTF-8 constraints and corrigendum handling
- IDN guidance (RFC 5890)
- XDG Base Directory conventions

### Platform/runtime dependencies
- Unix credential passing (`SCM_CREDS`/`SCM_CREDENTIALS` usage context)
- Linux-specific abstract socket and namespace behavior
- systemd machine-id source and systemd activation behavior
- launchd integration on macOS
- Windows SID/hardware profile handling
- AppArmor interaction for activation mediation

### Security-related implementation dependencies
- Out-of-band FD transport mechanism for `UNIX_FD`
- Optional policy features like header filtering and eavesdrop restrictions

## Risks and Sharp Edges in This Chunk
- Security-sensitive defaults and caveats:
  - Remote/non-loopback TCP is explicitly insecure/deprecated for normal deployments.
  - Abstract Unix sockets can bypass filesystem-centric sandbox assumptions (namespace mismatch risk).
  - Eavesdropping is deprecated and policy-sensitive.
- Specification incompleteness markers still present:
  - multiple `FIXME` notes (e.g., service file format precision, activation timeout policy, extension negotiation standardization).
- Interop ambiguity points called out in text:
  - some undefined behavior cases (e.g., interface omission conflict resolution, duplicate service files in same session dir).
  - precedence/choice differences for machine-id sources across implementations.
- Size/depth enforcement requirements are strict; parser/validator divergence is a likely interoperability and security risk area.
- AppArmor pre-start assumed-label checks can differ from post-start actual credentials, implying policy surprise if operators misconfigure `AssumedAppArmorLabel`.

## Unresolved / Cross-Chunk References
These are referenced in this chunk but definitions/details are outside the analyzed byte range or otherwise not defined within this chunk segment:
- `bus-messages-name-owner-changed`
- `bus-messages-start-service-by-name`
- `bus-messages-add-match`
- `bus-messages-become-monitor`
- `message-bus-properties-features`
- `term-bus-name`
- `term-unique-name`

Additionally, the `org.freedesktop.DBus` method/signal/property set is only started here (`Hello`) and continues beyond this chunk boundary.

## Worker Notes
- This report is intentionally chunk-local and does not attempt per-file merge/reconcile.
- No modifications were made outside:
  - `Docs/researches/chunks/sources/base-system/dbus/doc/dbus-specification.xml/chunk-fec26de373e6-00001-of-00002_research.md`

### Chunk 2: `chunk-fec26de373e6-00002-of-00002`

# Chunk Research: `sources/base-system/dbus/doc/dbus-specification.xml` (chunk-fec26de373e6-00002-of-00002)

## Scope
- Source file: `sources/base-system/dbus/doc/dbus-specification.xml`
- Byte range analyzed: `262144-348626`
- Approximate line span in full file: `5944-8137`
- Analysis boundary notes:
  - Chunk begins mid-paragraph immediately after discussion of bus connection/disconnect behavior.
  - Chunk contains the remainder of the specification document (`00002-of-00002`), including core bus API sections, optional interfaces, and glossary.

## High-Level Role Of This Chunk
This chunk specifies most of the message bus API surface exposed at `org.freedesktop.DBus` on `/org/freedesktop/DBus`, plus optional extension interfaces for monitoring, stats, and verbose logging. It defines:
- Name ownership lifecycle methods/signals and queue semantics.
- Service activation and activation environment APIs.
- Connection credential inspection APIs and legacy compatibility methods.
- Message filtering rule management (`AddMatch`/`RemoveMatch`).
- Bus capability discovery properties (`Features`, `Interfaces`).
- Optional privileged operational interfaces (`Monitoring`, `Debug.Stats`, `Verbose`).
- Terminology in the closing glossary.

## Visible APIs, Config, And Data

### Interface `org.freedesktop.DBus` methods
- `UINT32 RequestName (in STRING name, in UINT32 flags)`
  - Flags:
    - `DBUS_NAME_FLAG_ALLOW_REPLACEMENT = 0x1`
    - `DBUS_NAME_FLAG_REPLACE_EXISTING = 0x2`
    - `DBUS_NAME_FLAG_DO_NOT_QUEUE = 0x4`
  - Returns:
    - `DBUS_REQUEST_NAME_REPLY_PRIMARY_OWNER = 1`
    - `DBUS_REQUEST_NAME_REPLY_IN_QUEUE = 2`
    - `DBUS_REQUEST_NAME_REPLY_EXISTS = 3`
    - `DBUS_REQUEST_NAME_REPLY_ALREADY_OWNER = 4`
- `UINT32 ReleaseName (in STRING name)`
  - Returns:
    - `DBUS_RELEASE_NAME_REPLY_RELEASED = 1`
    - `DBUS_RELEASE_NAME_REPLY_NON_EXISTENT = 2`
    - `DBUS_RELEASE_NAME_REPLY_NOT_OWNER = 3`
- `ARRAY of STRING ListQueuedOwners (in STRING name)`
- `ARRAY of STRING ListNames ()`
- `ARRAY of STRING ListActivatableNames ()`
- `BOOLEAN NameHasOwner (in STRING name)`
- `UINT32 StartServiceByName (in STRING name, in UINT32 flags)`
  - Note: flags currently unused.
  - Returns:
    - `DBUS_START_REPLY_SUCCESS = 1`
    - `DBUS_START_REPLY_ALREADY_RUNNING = 2`
- `UpdateActivationEnvironment (in ARRAY<DICT_ENTRY<STRING,STRING>> environment)`
- `STRING GetNameOwner (in STRING name)`
  - Error on missing owner: `org.freedesktop.DBus.Error.NameHasNoOwner`
- `UINT32 GetConnectionUnixUser (in STRING bus_name)`
- `UINT32 GetConnectionUnixProcessID (in STRING bus_name)`
- `ARRAY<DICT_ENTRY<STRING,VARIANT>> GetConnectionCredentials (in STRING bus_name)`
- `ARRAY of BYTE GetAdtAuditSessionData (in STRING bus_name)` (legacy Solaris ADT)
- `ARRAY of BYTE GetConnectionSELinuxSecurityContext (in STRING bus_name)` (legacy)
- `AddMatch (in STRING rule)`
  - May error: `org.freedesktop.DBus.Error.OOM`
- `RemoveMatch (in STRING rule)`
  - May error: `org.freedesktop.DBus.Error.MatchRuleNotFound`
- `GetId (out STRING id)`

### Interface `org.freedesktop.DBus` signals
- `NameOwnerChanged (STRING name, STRING old_owner, STRING new_owner)`
- `NameLost (STRING name)`
- `NameAcquired (STRING name)`
- `ActivatableServicesChanged ()`

### Interface `org.freedesktop.DBus` properties
- `Read-only constant ARRAY of STRING Features`
  - Standardized feature keys listed in this chunk:
    - `ActivatableServicesChanged`
    - `AppArmor`
    - `HeaderFiltering`
    - `SELinux`
    - `SystemdActivation`
  - Non-standard keys guidance: use reversed-domain names containing `.`.
- `Read-only constant ARRAY of STRING Interfaces`
  - Lists optional interfaces on `/org/freedesktop/DBus`.
  - Explicitly excludes standard `org.freedesktop.DBus`, `org.freedesktop.DBus.Properties`, `org.freedesktop.DBus.Peer`, `org.freedesktop.DBus.Introspectable`.

### Optional interface `org.freedesktop.DBus.Monitoring`
- `BecomeMonitor (in ARRAY of STRING rule, in UINT32 flags)`
  - `flags` must be `0`.
  - Converts caller into a monitor connection.

### Optional interface `org.freedesktop.DBus.Debug.Stats`
- `GetStats (out ARRAY<DICT_ENTRY<STRING,VARIANT>> stats)`
  - Standardized keys include:
    - `Serial`
    - `ActiveConnections`
    - `IncompleteConnections`
    - `MatchRules`
    - `PeakMatchRules`
    - `PeakMatchRulesPerConnection`
    - `BusNames`
    - `PeakBusNames`
    - `PeakBusNamesPerConnection`
  - Reference implementation extra keys (libdbus internals):
    - `ListMemPoolUsedBytes`
    - `ListMemPoolCachedBytes`
    - `ListMemPoolAllocatedBytes`
- `GetConnectionStats (in STRING connection, out ARRAY<DICT_ENTRY<STRING,VARIANT>> stats)`
  - Standardized keys include:
    - `Serial`, `UniqueName`
    - `MatchRules`, `PeakMatchRules`
    - `BusNames`, `PeakBusNames`
    - `IncomingMessages`, `IncomingBytes`, `IncomingFDs`, `PeakIncomingBytes`, `PeakIncomingFDs`
    - `OutgoingMessages`, `OutgoingBytes`, `OutgoingFDs`, `PeakOutgoingBytes`, `PeakOutgoingFDs`
- `GetAllMatchRules (out ARRAY<DICT_ENTRY<STRING,ARRAY<STRING>>> rules)`

### Optional interface `org.freedesktop.DBus.Verbose`
- `EnableVerbose ()`
- `DisableVerbose ()`

### Data model and encoding rules surfaced in this chunk
- Name ownership model: each well-known name has a queue with one primary owner plus queued contenders.
- `GetConnectionCredentials` dictionary key namespace:
  - Keys without `.` are standardized.
  - Extension keys should be namespaced using reversed domain names.
- Standardized `GetConnectionCredentials` keys and types:
  - `UnixUserID` (`UINT32`)
  - `UnixGroupIDs` (`ARRAY<UINT32>`, sorted; must be complete-or-absent)
  - `ProcessFD` (`UNIX_FD`, process-pinning descriptor)
  - `ProcessID` (`UINT32`)
  - `WindowsSID` (`STRING`)
  - `LinuxSecurityLabel` (`ARRAY<BYTE>`, NUL-terminated byte string in unspecified ASCII-compatible encoding)

## Control Flow And Behavioral Semantics

### Name request/release control flow
- `RequestName` behavior is explicitly procedural:
  - If caller already primary owner: update per-caller flags only.
  - Else if current primary owner allows replacement and caller requested replacement: caller moves to queue head.
  - Else if caller already queued: update its flags.
  - Else: append caller to queue.
  - After operations, any non-primary entry with `DO_NOT_QUEUE` is removed.
- `REPLACE_EXISTING` is one-shot at call time, not persistent queue state.
- `ReleaseName` removes caller from ownership or queue; if primary owner leaves, next queued contender becomes primary.

### Name lifecycle signaling
- `NameOwnerChanged` is the general notification for appearance/disappearance/owner changes.
- `NameLost` and `NameAcquired` are direct per-application ownership change notifications.

### Service activation control flow
- `StartServiceByName` explicitly triggers activation, but spec warns about TOCTOU races and recommends relying on autostart side effects of normal method calls.
- `ActivatableServicesChanged` is optional and feature-gated via the `Features` property.
- `UpdateActivationEnvironment` mutates activation-time env vars; constrained to valid UTF-8 names/values.

### Monitor mode transition semantics
- `BecomeMonitor` is a one-way behavioral conversion of a connection:
  - Loses all bus names (including unique name) and existing match rules.
  - Cannot send messages.
  - Receives broad/eavesdropped traffic per provided rules.
  - Empty rule list is treated as “match everything”.

### Stats semantics
- Debug stats methods return dictionaries with standardized keys plus implementation-defined additions.
- Some terms are explicitly implementation-defined (e.g., exact criteria for active/incomplete connections), though reference daemon behavior is described.

## Dependencies And Integration Points

### Referenced standard interfaces and objects
- Standard interfaces expected on bus object:
  - `org.freedesktop.DBus.Introspectable`
  - `org.freedesktop.DBus.Peer`
  - `org.freedesktop.DBus.Properties`
- Primary object path for bus control surfaces: `/org/freedesktop/DBus`.

### External frameworks/OS features explicitly mentioned
- Security mediation integrations:
  - AppArmor
  - SELinux
- Activation integration:
  - systemd activation (`SystemdService` in `.service` files)
- Credential/backend platform concepts:
  - POSIX UIDs/GIDs/PIDs
  - Windows SID
  - Linux `SO_PEERPIDFD` for stable process identity
  - SELinux/Smack/AppArmor security labels
  - Solaris ADT auditing data (`adt_export_session_data()`)

### Spec-version and compatibility notes embedded in this chunk
- `GetConnectionCredentials` introduced in D-Bus 1.7; older buses require fallback to older per-credential methods.
- `Features`, `Interfaces`, `Peer` support, and `Properties` support in reference bus noted as added in 1.11.x.
- `Debug.Stats` and `Verbose` interfaces are optional and compile-time switchable in reference implementation.

## Risks, Misuse Hazards, And Operational Constraints
- Privilege boundary risk:
  - Monitoring/stats/verbose interfaces expose sensitive operational data; spec recommends administrative restriction on multi-user buses.
- TOCTOU hazard:
  - `StartServiceByName` success does not guarantee service availability for subsequent calls.
- Process identity ambiguity risk:
  - `ProcessID` is reusable; `ProcessFD` is recommended where available to avoid PID reuse attacks.
- Encoding/interop pitfalls:
  - `UpdateActivationEnvironment` cannot carry non-UTF-8 entries.
  - `LinuxSecurityLabel` uses byte array with trailing ` ` and unspecified ASCII-compatible encoding.
- Implementation variance risk:
  - Additional stats/credential keys and semantics are intentionally extensible; clients must ignore unknown keys.
  - Duplicate entries in `GetAllMatchRules` values are explicitly unspecified.
- Resource impact:
  - Monitoring can increase bus memory/time consumption enough to perturb deliveries in edge conditions.

## Unresolved Cross-Chunk And Internal References
Because this is `00002-of-00002`, several referenced concepts are defined outside this byte range (likely chunk `00001-of-00002`):
- Name syntax and UUID/address specs: `message-protocol-names-bus`, `uuids`, `addresses`.
- Service activation detail sections: `message-bus-starting-services`, `message-bus-starting-services-systemd`.
- Routing/match syntax: `message-bus-routing-match-rules`.
- Standard interfaces definitions: `standard-interfaces-properties`, `standard-interfaces-introspectable`, `standard-interfaces-peer`.
- Earlier core method definitions referenced by link:
  - `bus-messages-hello`
- Signal/property relations referenced by link:
  - `message-bus-properties-features`
- Legacy vs newer security-context semantics reference:
  - Distinction between `GetConnectionSELinuxSecurityContext` and `GetConnectionCredentials/LinuxSecurityLabel` is described here, but older method history context likely appears earlier.

## Glossary Content Present In This Chunk
This chunk includes final glossary entries defining:
- Bus Name
- Message
- Message Bus
- Name
- Namespace
- Object
- One-to-One
- Path
- Queued Name Owner
- Service
- Service Description Files
- Unique Connection Name

These terms clarify semantics used by the bus API and queue/ownership model above.

## Chunk-Only Conclusion
This chunk provides the normative behavior for most of the public message-bus management API and optional diagnostic/admin interfaces. The most consequential semantics are the deterministic name-owner queue algorithm (`RequestName`/`ReleaseName`), feature/property-based capability discovery, and privilege-sensitive monitor/stats surfaces. Client implementations consuming these APIs should be defensive against implementation-defined extensions, version variability, and race conditions in explicit activation paths.
