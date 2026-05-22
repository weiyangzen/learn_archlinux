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
