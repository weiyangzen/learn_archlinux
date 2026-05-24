# Research: sources/gaming/wine/dlls/wsdapi/tests/discovery.c

Source group: `group-019845-ff931ee50e8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wsdapi/tests/Makefile.in`
- **Purpose**: Defines the `wsdapi` test DLL target and which test sources are compiled into it.
- **Important symbols/config**:
  - `TESTDLL = wsdapi.dll`
  - `IMPORTS = wsdapi ole32 oleaut32 user32 ws2_32 advapi32 iphlpapi rpcrt4`
  - `SOURCES = address.c discovery.c memory.c msgparams.c xml.c`
- **Dependencies**: Explicitly links COM (`ole32`), networking (`ws2_32`, `iphlpapi`), RPC (`rpcrt4`), plus `wsdapi` itself.
- **Integration role**: Aggregates all WSD API behavior tests into one module; import list hints which subsystems each test file exercises.
- **Risks**: Missing import updates when adding new tests can silently break linking/runtime coverage.
- **Study notes**: Use this file first to map test surface area and external subsystem touchpoints.

## `sources/gaming/wine/dlls/wsdapi/tests/address.c`
- **Purpose**: Validates `IWSDUdpAddress` creation, COM interface exposure, and state transitions for transport address/port/message type/sockaddr.
- **Important symbols/config**:
  - Test entrypoints: `CreateUdpAddress_tests`, `GetSetTransportAddress_udp_tests`, `GetSetPort_udp_tests`, `GetSetMessageType_udp_tests`, `GetSetSockaddr_udp_tests`.
  - API focus: `WSDCreateUdpAddress`, `Set/GetTransportAddress`, `Set/GetPort`, `Set/GetMessageType`, `Set/GetSockaddr`.
  - Behavioral marker: `todo_wine` around IPv6-with-port string roundtrip.
- **Dependencies**: Winsock init/cleanup (`WSAStartup`, `WSACleanup`), COM init (`CoInitialize`), WSD COM interfaces.
- **Integration role**: Defines expected contract for Wine’s UDP address object, including HRESULTs for invalid input and interface `QueryInterface` compatibility.
- **Risks**:
  - Platform differences (documented Windows quirks: e.g., `GetPort(NULL)` AV, IPv6 port handling).
  - Potential fragility around address normalization and string formatting.
- **Study notes**: Good reference for subtle separation between socket port and `IWSDUdpAddress` logical port; tests explicitly verify they are not always coupled.

## `sources/gaming/wine/dlls/wsdapi/tests/discovery.c`
- **Purpose**: End-to-end tests for WSD discovery publish/unpublish/probe handling, including real UDP multicast/unicast traffic inspection and SOAP payload validation.
- **Important symbols/config**:
  - Network constants: `SEND_ADDRESS_IPV4`, `SEND_ADDRESS_IPV6`, `SEND_PORT`.
  - Core tests: `CreateDiscoveryPublisher_tests`, `CreateDiscoveryPublisher_XMLContext_tests`, `Publish_tests`, `UnPublish_tests`.
  - Custom notify sink: `IWSDiscoveryPublisherNotifyImpl` with `ProbeHandler`/`ResolveHandler`.
  - Multithread receiver infra: `messageStorage`, `listening_thread`, `start_listening*`.
  - Firewall helpers: `is_firewall_enabled`, `is_process_elevated`, `set_firewall`.
- **Dependencies**:
  - Winsock + adapter enumeration (`GetAdaptersAddresses`), RPC UUID APIs, COM, `netfw` firewall COM interfaces.
  - WSD XML helper APIs (`WSDXMLBuildAnyForSingleElement`, `WSDFreeLinkedMemory`).
- **Integration role**: Acts as high-fidelity integration test between WSD publisher logic, XML serialization, transport behavior, and host networking/firewall conditions.
- **Risks**:
  - Highly environment-sensitive (network interfaces, multicast support, admin privileges, firewall state).
  - Timing flakiness from thread scheduling/timeouts.
  - Possible leaks/cleanup edge cases when early `goto` paths are taken.
- **Study notes**: Most valuable file for protocol-level expected SOAP output (Hello/Bye/ProbeMatches fields, namespaces, AppSequence semantics) and COM sink lifecycle behavior.

## `sources/gaming/wine/dlls/wsdapi/tests/memory.c`
- **Purpose**: Tests linked-memory allocation/free semantics and pointer alignment guarantees for WSD allocator helpers.
- **Important symbols/config**:
  - `ALIGNMENT = 2 * sizeof(void*)`
  - `NUM_ITERATIONS = 100`
  - API focus: `WSDAllocateLinkedMemory`, `WSDFreeLinkedMemory`.
- **Dependencies**: Minimal (`windows.h`, `wsdapi.h`, Wine test harness).
- **Integration role**: Verifies allocator behavior relied on by XML and discovery tests that pass around linked WSD object graphs.
- **Risks**:
  - Test allows allocation against previously freed parent pointer; may hide UAF-class behavior if implementation changes.
  - No stress/concurrency coverage.
- **Study notes**: Useful for inferred ABI assumptions (alignment and independent free behavior).

## `sources/gaming/wine/dlls/wsdapi/tests/msgparams.c`
- **Purpose**: Covers `IWSDUdpMessageParameters` object behavior: creation/interface identity, local/remote address storage, retransmit parameter defaults and mutability.
- **Important symbols/config**:
  - Tests: `CreateUdpMessageParameters_tests`, `LocalAddress_tests`, `RemoteAddress_tests`, `RetransmitParams_tests`.
  - Key struct: `WSDUdpRetransmitParams`.
  - Expected defaults: `ulRepeat=1`, min/max/upper delays `50/250/450`.
- **Dependencies**: COM + Winsock + WSD address/message-parameter interfaces.
- **Integration role**: Locks down caller-visible message-parameter semantics used by higher-level discovery messaging paths.
- **Risks**:
  - Confirms permissive acceptance of seemingly invalid retransmit values; this can propagate bad runtime config.
  - Reference-count correctness is central; regressions could leak or prematurely free shared address objects.
- **Study notes**: Explicitly documents ownership expectation: returned local/remote address is same object instance with refcount increments.

## `sources/gaming/wine/dlls/wsdapi/tests/xml.c`
- **Purpose**: Validates WSD XML helper APIs for element construction, tree linking, lookup by namespace/localname, and XML context namespace/name registration behavior.
- **Important symbols/config**:
  - Large-input guard setup: `largeText`, `largeTextSize` (~10k WCHAR bytes) used to assert >8192-character rejection.
  - Tests: `BuildAnyForSingleElement_tests`, `AddChild_tests`, `AddSibling_tests`, `GetValueFromAny_tests`, `XMLContext_AddNamespace_tests`, `XMLContext_AddNameToNamespace_tests`.
  - Prefix conflict behavior checks (`un0`, `un2` auto-prefix generation).
- **Dependencies**: WSD XML data structures/APIs plus Wine harness.
- **Integration role**: Defines low-level XML object graph and namespace mechanics relied upon by discovery publish/probe message construction.
- **Risks**:
  - Tests expose non-obvious behavior (namespace `Names` array left empty), which may differ from intuitive expectations and surprise consumers.
  - Tree-shape invariants are strict; small implementation changes can break many downstream paths.
- **Study notes**: Best source for argument-validation matrix (`E_INVALIDARG`, `E_POINTER`, `E_FAIL`) and for understanding how WSD XML APIs clone vs reuse caller data.

