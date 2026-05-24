# Research: sources/gaming/wine/dlls/wsdapi/wsdapi_internal.h

Source group: `group-019844-8745ad92cb7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wsdapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `wsdapi.dll` implementation.
- **Important symbols/config**:
  - `MODULE = wsdapi.dll`, `IMPORTLIB = wsdapi`.
  - `IMPORTS = bcrypt iphlpapi rpcrt4 user32 webservices ws2_32` shows crypto RNG, adapter enumeration, RPC UUIDs, WebServices XML APIs, and sockets are core dependencies.
  - `SOURCES` wires core subsystems: addressing, discovery, memory, message params, network, SOAP, XML.
- **Integration role**: Declares the boundary between this DLL and other Wine/Win32 libs.
- **Risks**: Missing source in `SOURCES` or import mismatch would fail link/runtime symbol resolution.
- **Study notes**: Treat this file as the top-level map of module responsibilities.

## `sources/gaming/wine/dlls/wsdapi/address.c`
- **Purpose**: Implements `IWSDUdpAddress` COM object and `WSDCreateUdpAddress`.
- **Important symbols/config**:
  - `IWSDUdpAddressImpl` stores `SOCKADDR_STORAGE`, cached IPv4/IPv6 strings, `port`, and `WSDUdpMessageType`.
  - COM core: `QueryInterface/AddRef/Release`.
  - Address conversion: `SetTransportAddress` via `GetAddrInfoW`; `GetTransportAddressEx` via `WSAAddressToStringW`.
  - Family validation in `GetSockaddr` (`AF_INET`/`AF_INET6` only).
- **Dependencies**: Winsock address APIs + shared internal headers.
- **Integration role**: Canonical transport-address carrier used by network and message-parameter paths.
- **Risks**:
  - Many methods are stubs (`Serialize/Deserialize`, Exclusive, TTL, Alias) returning `E_NOTIMPL`.
  - `SetTransportAddress` returns `HRESULT_FROM_WIN32(ret)` where `ret` is `getaddrinfo` status (not always Win32 error semantics).
- **Study notes**: Useful to trace how remote sender addresses are preserved for ProbeMatch unicast responses.

## `sources/gaming/wine/dlls/wsdapi/discovery.c`
- **Purpose**: Implements `IWSDiscoveryPublisher` lifecycle and publish/match operations.
- **Important symbols/config**:
  - `IWSDiscoveryPublisherImpl`: xml context, address family, sink list, thread handles, duplicate message ID list.
  - `SetAddressFamily` is one-shot (`STG_E_INVALIDFUNCTION` if reset).
  - `RegisterNotificationSink` starts networking lazily via `init_networking`.
  - `PublishEx/UnPublish` call SOAP senders (`send_hello_message`, `send_bye_message`).
  - `MatchProbeEx` checks probe types and sends ProbeMatches.
- **Dependencies**: `network.c`, `soap.c`, XML context API, Wine list/critical section primitives.
- **Integration role**: Central orchestrator bridging incoming UDP SOAP probes to notification sinks and outgoing discovery announcements.
- **Risks**:
  - Several APIs still `E_NOTIMPL` (`MatchResolve*`, scope matching rules, discovery provider creation).
  - Scope matching is explicitly unimplemented (only logs FIXME).
- **Study notes**: Destruction path is important: stops networking, releases sinks, clears message ID cache, deletes critical sections.

## `sources/gaming/wine/dlls/wsdapi/memory.c`
- **Purpose**: Implements linked-memory allocation model (`WSDAllocateLinkedMemory` family).
- **Important symbols/config**:
  - Hidden header `struct memory_allocation` with magic `0xB10C5EED`, sibling entry, and child list.
  - Parent-child ownership tree supports recursive free (`free_allocation`).
  - `WSDAttachLinkedMemory`/`WSDDetachLinkedMemory` mutate ownership graph.
- **Dependencies**: Wine list, Win32 secure zeroing.
- **Integration role**: Foundational memory discipline for XML/SOAP object graphs; many higher layers rely on tree-free semantics.
- **Risks**:
  - No synchronization; concurrent attach/detach/free on same objects is unsafe.
  - Invalid pointers silently no-op in several APIs, which can hide bugs.
- **Study notes**: Understanding this allocator is key to reasoning about lifetime in `soap.c` and `xml.c`.

## `sources/gaming/wine/dlls/wsdapi/msgparams.c`
- **Purpose**: Implements `IWSDUdpMessageParameters` (and base `IWSDMessageParameters`) plus factory.
- **Important symbols/config**:
  - Holds `localAddress`/`remoteAddress` COM refs and `WSDUdpRetransmitParams`.
  - Default retransmit values set in `WSDCreateUdpMessageParameters` (`repeat=1`, min/max/upper delay preset).
  - Base getters return `E_ABORT` when address unset; setters replace and refcount correctly.
- **Dependencies**: `IWSDAddress` interface contracts.
- **Integration role**: Carries transport metadata between receiver pipeline and discovery callbacks/replies.
- **Risks**:
  - `GetLowerParameters` is unimplemented.
  - Mixed use of `E_POINTER` vs `E_INVALIDARG` across methods may differ from strict Windows behavior.
- **Study notes**: Probe handling path depends on this object to hand remote endpoint to `send_probe_matches_message`.

## `sources/gaming/wine/dlls/wsdapi/network.c`
- **Purpose**: UDP multicast/unicast send + multicast listener threading for WS-Discovery.
- **Important symbols/config**:
  - Discovery endpoint hardcoded: `239.255.255.250:3702` and `FF02::C:3702`.
  - Randomized send/backoff via `BCryptGenRandom`, `UDP_MIN/MAX/UPPER_DELAY`.
  - Per-interface listener sockets from `GetAdaptersAddresses`, `SO_REUSEADDR`, multicast join, send-interface selection.
  - Threaded model: one listener thread per interface/family; send uses detached thread per adapter in multicast path.
- **Dependencies**: Winsock, `iphlpapi`, `bcrypt`, discovery/message parsing callbacks.
- **Integration role**: Runtime I/O layer under publisher operations and incoming probe dispatch.
- **Risks**:
  - Limited to `MAX_WSD_THREADS` (20); excess interfaces are dropped.
  - Some socket options use `IPPROTO_IP` in dual-family setup; correctness for IPv6-specific options warrants scrutiny.
  - Minimal error recovery; some failures just skip adapters.
- **Study notes**: `process_received_message` currently only handles `MSGTYPE_PROBE`.

## `sources/gaming/wine/dlls/wsdapi/soap.c`
- **Purpose**: SOAP/XML construction, transmission, and parsing for WS-Discovery messages.
- **Important symbols/config**:
  - Namespace/action constants for WS-Addressing, WS-Discovery, SOAP envelope.
  - Builders: `send_hello_message`, `send_bye_message`, `send_probe_matches_message`.
  - Serializer path: WSDXML tree -> WebServices writer -> bytes -> UDP send.
  - Parser path: WebServices reader -> WSDXML tree -> `WSD_SOAP_MESSAGE`; duplicate detection via message ID cache.
  - Utilities: UTF-8/WCHAR conversion, attribute/element duplication, typed list parsing/building.
- **Dependencies**: `webservices` API, RPC UUID helpers, linked-memory allocator, XML context helpers, network senders.
- **Integration role**: Protocol core translating between internal object model and wire-format WS-Discovery SOAP.
- **Risks**:
  - Parser currently recognizes only Probe action (`MSGTYPE_PROBE`); others effectively unsupported.
  - Multiple failure paths collapse to generic `E_FAIL`/`E_OUTOFMEMORY`.
  - Namespace/attribute assumptions may be fragile against atypical but valid SOAP variants.
- **Study notes**: This file is the highest-value target for feature-completeness and wire-compatibility audits.

## `sources/gaming/wine/dlls/wsdapi/wsdapi.spec`
- **Purpose**: Export table for `wsdapi.dll` functions in Wine.
- **Important symbols/config**:
  - Implemented exports include linked-memory APIs, UDP address/message parameter creation, discovery publisher creation, XML helpers.
  - Many functions are marked `stub` (device host/proxy, HTTP transport, fault handling, URI encode/decode, etc.).
- **Dependencies**: Must align with implemented C entrypoints/signatures.
- **Integration role**: ABI contract presented to Windows applications.
- **Risks**: Large surface still stubbed means many callers will hit unimplemented behavior despite successful DLL load.
- **Study notes**: Good checklist for prioritizing future implementation coverage.

## `sources/gaming/wine/dlls/wsdapi/wsdapi_internal.h`
- **Purpose**: Internal shared definitions/prototypes across `wsdapi` source files.
- **Important symbols/config**:
  - `WSD_MAX_TEXT_LENGTH = 8192`, `MAX_WSD_THREADS = 20`.
  - `IWSDiscoveryPublisherImpl` structure defines runtime state layout.
  - Declares networking and SOAP helper APIs and parser entrypoint.
  - Message type constants: `MSGTYPE_UNKNOWN`, `MSGTYPE_PROBE`.
- **Dependencies**: Winsock, COM, public `wsdapi.h`, Wine list.
- **Integration role**: Glue contract between discovery/network/soap/xml internals.
- **Risks**: Any struct/layout drift vs implementation files can introduce subtle bugs; thread-handle limits are hardcoded.
- **Study notes**: Start here when tracing cross-file control flow.

## `sources/gaming/wine/dlls/wsdapi/xml.c`
- **Purpose**: XML utility layer + `IWSDXMLContext` implementation + several exported WSD XML helpers.
- **Important symbols/config**:
  - Helpers: `duplicate_string`, `duplicate_name`, namespace duplication.
  - Tree ops: `WSDXMLAddChild`, `WSDXMLAddSibling`, `WSDXMLBuildAnyForSingleElement`, `WSDXMLCleanupElement`, `WSDXMLGetValueFromAny`.
  - `IWSDXMLContextImpl` stores namespace list and auto-prefix generator (`un0..un999`).
  - Namespace/name management: find-or-add semantics and optional cloned outputs.
- **Dependencies**: linked-memory allocator and Wine list.
- **Integration role**: Structural backbone for SOAP message construction/parsing and namespace resolution.
- **Risks**:
  - Prefix generation hard limit (`<1000`) can fail in pathological namespace churn.
  - `WSDXMLGetValueFromAny` only scans siblings at one level; callers must pass correct subtree.
- **Study notes**: Combined with `memory.c`, this explains ownership/lifetime of almost all WSDXML objects in the module.

