# Research: sources/desktop/qtbase/src/network/kernel/qnetworkinterface_uikit_p.h

Source group: `group-014463-e2ec22b31461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/network/kernel/qnetworkdatagram.cpp`
- **Purpose**: Implements `QNetworkDatagram` behavior (payload + UDP metadata: sender/destination, ports, hop limit, interface index) and reply-construction helpers.
- **Important symbols/config**: `QNetworkDatagram::isValid`, setters/getters, `makeReply_helper`, `makeReply_helper_inplace`, `isNonMulticast`; compiled out with `QT_NO_UDPSOCKET`.
- **Dependencies**: `qnetworkdatagram.h`, private header `qnetworkdatagram_p.h`, `QHostAddress`, `QByteArray`, Qt metatype machinery.
- **Integration role**: Data container used by `QUdpSocket` read/write paths; supports metadata propagation for advanced UDP scenarios.
- **Risks**: Cross-platform metadata support is partial (doc calls this out); `makeReply` intentionally drops/adjusts sender info for multicast/broadcast edge cases; callers may assume metadata is always preserved when it is not.
- **Study notes**: Compare lvalue/rvalue `makeReply` semantics with header overloads; note `hopLimit=-1` and `ifindex=0` as “OS/default/unknown” sentinels.

### `sources/desktop/qtbase/src/network/kernel/qnetworkdatagram.h`
- **Purpose**: Public API declaration for `QNetworkDatagram`.
- **Important symbols/config**: Constructors, move/copy ops, `clear/isValid/isNull`, sender/destination APIs, `hopLimit`, `interfaceIndex`, ref-qualified `makeReply` overloads.
- **Dependencies**: `QByteArray`, `QHostAddress`, Qt metatype/visibility macros; guarded by `QT_NO_UDPSOCKET`.
- **Integration role**: Stable public type consumed by socket APIs and user code.
- **Risks**: Typo in fallback signature parameter (`paylaod`) is harmless but worth noticing for code reading; private pointer ownership relies on correct move/destructor paths.
- **Study notes**: Review `Q_DECLARE_SHARED(QNetworkDatagram)` implications and explicit private ctor used by internals.

### `sources/desktop/qtbase/src/network/kernel/qnetworkdatagram_p.h`
- **Purpose**: Private storage/layout for datagram and packet header metadata.
- **Important symbols/config**: `QIpPacketHeader` fields (`sender/destination`, `ifindex`, `hopLimit`, SCTP-related `streamNumber/endOfRecord`), `QNetworkDatagramPrivate`.
- **Dependencies**: Qt private network global header, `QHostAddress`, `QByteArray`.
- **Integration role**: Shared backing state used by `QNetworkDatagram` and related transports.
- **Risks**: Private ABI may change; sentinel defaults (`-1`, `0`) must be interpreted consistently by all users.
- **Study notes**: SCTP fields exist even though UDP-facing API doesn’t expose them directly.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinformation.cpp`
- **Purpose**: Implements `QNetworkInformation` singleton, backend discovery/loading, factory list management, and backend signal forwarding.
- **Important symbols/config**: `QFactoryLoader` (`/networkinformation`), global `dataHolder` with mutex + singleton instance, `initializeList`, `create(name/features)`, `createDummy`, `loadDefaultBackend`.
- **Dependencies**: Qt plugin/factory infrastructure, `QCoreApplication`, threading/mutex types, private/public `qnetworkinformation` headers.
- **Integration role**: Runtime broker between app-facing network-state API and platform/plugin backends.
- **Risks**: Singleton/thread affinity constraints (must load in app thread); backend selection order depends on advertised feature counts; if plugin metadata is wrong, capability checks can mislead behavior.
- **Study notes**: Default load path: platform-specific name -> any reachability backend -> dummy backend; review comments on reachability reliability limitations.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinformation.h`
- **Purpose**: Public API for network state abstraction (reachability, captive portal, transport medium, metered).
- **Important symbols/config**: Enums `Reachability`, `TransportMedium`, `Feature`; static loaders `loadDefaultBackend/loadBackendByName/loadBackendByFeatures`; singleton `instance`.
- **Dependencies**: `QObject`, QString types, Qt flag macros.
- **Integration role**: High-level reactive API (properties + signals) for connectivity-aware app logic.
- **Risks**: Consumers may over-trust reachability semantics across OSes; API is singleton so lifecycle/threading assumptions matter.
- **Study notes**: Deprecated `load(...)` overloads remain for compatibility; use new explicit APIs.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinformation_p.h`
- **Purpose**: Semi-private backend interface + plugin factory contract for `QNetworkInformation`.
- **Important symbols/config**: `QNetworkInformationBackend` lock-protected state, `setReachability/setBehindCaptivePortal/setTransportMedium/setMetered`, plugin name constants (`networklistmanager`, `applenetworkinformation`, `android`, `networkmanager`), `QNetworkInformationBackendFactory` + IID.
- **Dependencies**: QObject/signals, `QReadWriteLock`, private network globals.
- **Integration role**: Extension point for platform/custom plugins.
- **Risks**: Backend implementations must emit via setters only; misreporting `featuresSupported()` breaks loader feature-based selection.
- **Study notes**: Read/write lock avoids races between notifier updates and API reads.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface.cpp`
- **Purpose**: Cross-platform core implementation of `QNetworkInterface` and `QNetworkAddressEntry` API logic not tied to one OS backend.
- **Important symbols/config**: `postProcess` computes missing IPv4 broadcast from netmask; manager singleton; `QNetworkAddressEntry` lifetime/dns-eligibility APIs; debug stream operators.
- **Dependencies**: `qnetworkinterface_p.h`, Qt container/value classes, `QHostAddress`, `QDeadlineTimer`.
- **Integration role**: Public facade over platform-specific scans (`QNetworkInterfaceManager::scan` in OS files).
- **Risks**: Some fields depend on platform reporting quality; up/down flags affect DNS eligibility rewriting; netmask mismatch clears state.
- **Study notes**: `allAddresses()` only returns addresses on `IsUp` interfaces.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface.h`
- **Purpose**: Public declarations for interface/address models and querying APIs.
- **Important symbols/config**: `QNetworkAddressEntry` (IP/netmask/broadcast/lifetime/DNS eligibility), `QNetworkInterface` (`InterfaceFlags`, `InterfaceType`, lookup/all methods).
- **Dependencies**: Qt shared data/metatype systems, `QHostAddress`.
- **Integration role**: Stable API surface for interface discovery and metadata.
- **Risks**: Consumers may assume full type fidelity; docs already note platform limitations (e.g., Android type often unknown).
- **Study notes**: `QNetworkAddressEntry` currently unique_ptr-backed (not implicitly shared yet; comment hints Qt7 direction).

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface_linux.cpp`
- **Purpose**: Linux netlink-based implementation of interface/address scanning.
- **Important symbols/config**: `processNetlinkRequest` template parser, `getInterfaces` (RTM_GETLINK), `getAddresses` (RTM_GETADDR), `probeIfType`, `QNetworkInterfaceManager::scan`.
- **Dependencies**: Linux netlink/ioctl headers (`rtnetlink`, `if_arp`, `wireless`), safe socket/ioctl wrappers, endian helpers.
- **Integration role**: Primary high-fidelity Linux backend for interface metadata, MTU, type, lifetimes, DNS eligibility.
- **Risks**: Parsing kernel-provided netlink payloads is sensitive to malformed/short messages (guarded but still complex); ioctl name copying and attribute assumptions require careful bounds discipline.
- **Study notes**: IPv6 DAD-failed addresses are dropped; link-local IPv6 addresses get scope IDs set to interface name.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface_p.h`
- **Purpose**: Private data structures and manager interface for network interface subsystem.
- **Important symbols/config**: `QNetworkAddressEntryPrivate`, `QNetworkInterfacePrivate`, `calculateDnsEligibility`, `QNetworkInterfaceManager` API.
- **Dependencies**: `QSharedData`, `QDeadlineTimer`, host address internals (`qhostaddress_p.h` classification).
- **Integration role**: Internal state shared between public API and OS-specific scanners.
- **Risks**: Eligibility heuristic is policy-sensitive; private header changes can ripple to platform files.
- **Study notes**: DNS eligibility heuristic intentionally mirrors Windows-like behavior for consistency.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface_uikit_p.h`
- **Purpose**: Compatibility shim providing missing networking structs/macros on UIKit SDK targets.
- **Important symbols/config**: Defines for `IFM_*`, IPv6 lifetime/stat structs, `in6_ifreq`, `SIOCGIFAFLAG_IN6`, `SIOCGIFALIFETIME_IN6`.
- **Dependencies**: Platform C ABI expectations for iOS/tvOS/watchOS.
- **Integration role**: Enables BSD-style interface/lifetime codepaths to compile on Apple mobile SDKs lacking headers.
- **Risks**: Divergence from platform ABI/header evolution could break ioctl interactions.
- **Study notes**: Pure portability glue; no runtime logic.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface_unix.cpp`
- **Purpose**: Unix/BSD/generic interface scanning fallback and per-platform `getifaddrs` logic.
- **Important symbols/config**: `addressFromSockaddr`, `interfaceListing`, platform branches (`!getifaddrs`, Linux-glibc AF_PACKET, BSD AF_LINK + ioctl media probes), `getAddressExtraInfo`.
- **Dependencies**: `getifaddrs`, ioctl/socket APIs, platform headers/macros.
- **Integration role**: Non-Windows, non-netlink or generic backend path for interface enumeration.
- **Risks**: Many platform conditionals increase maintenance risk; interface label/index matching can be subtle; fallback paths have less metadata completeness.
- **Study notes**: BSD path enriches IPv6 address lifetimes/temporary-deprecated detection via extra ioctls.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface_unix_p.h`
- **Purpose**: Unix-private helper definitions and flag conversion.
- **Important symbols/config**: `convertFlags(rawFlags)` mapping `IFF_*` to `QNetworkInterface::InterfaceFlags`; conditional include of Linux `if.h` when netlink enabled.
- **Dependencies**: POSIX socket/interface headers, Qt private unix net helpers.
- **Integration role**: Shared utility for Unix/Linux scanners.
- **Risks**: Macro availability differences across OSes (guarded with `#ifdef`).
- **Study notes**: Centralized flag translation keeps platform files consistent.

### `sources/desktop/qtbase/src/network/kernel/qnetworkinterface_win.cpp`
- **Purpose**: Windows implementation of interface enumeration and local domain-name helper.
- **Important symbols/config**: `GetAdaptersAddresses` parsing, IfType-to-Qt type mapping, DAD invalid filtering, address lifetime + DNS eligibility extraction, name/index conversion via LUID APIs.
- **Dependencies**: Winsock, IP Helper API (`iphlpapi`), Win32 conversion utilities.
- **Integration role**: Windows backend for `QNetworkInterfaceManager::scan`.
- **Risks**: Dynamic buffer sizing and Windows structure-version assumptions; IPv4/IPv6 index duality can cause subtle identity issues.
- **Study notes**: Uses `FriendlyName` plus technical name; sets defaults like `CanBroadcast`.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy.cpp`
- **Purpose**: Core implementation of `QNetworkProxy`, `QNetworkProxyQuery`, and `QNetworkProxyFactory` global behavior.
- **Important symbols/config**: `QGlobalNetworkProxy` singleton, application proxy vs factory vs system proxy precedence, default capability table, HTTP header support on proxies, local-host bypass.
- **Dependencies**: Optional socks/http socket engine handlers, `QNetworkRequest` private header support for headers, mutex/thread safety primitives.
- **Integration role**: Central policy layer for proxy resolution used by sockets/network access stack.
- **Risks**: Global mutable proxy configuration is process-wide state; precedence changes can have surprising app-wide effects; local-host bypass logic is hostname/IP-based and policy-critical.
- **Study notes**: Ensures `NoProxy` is appended in system-proxy path to preserve listen-capability fallback behavior.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy.h`
- **Purpose**: Public API definitions for proxy objects, proxy query descriptors, and proxy factory abstraction.
- **Important symbols/config**: `ProxyType`, `Capability` flags, `QNetworkProxyQuery::QueryType`, static app/system proxy APIs.
- **Dependencies**: `QNetworkRequest`, `QHttpHeaders`, shared-data macros.
- **Integration role**: User-facing contract for configuring and customizing proxy behavior.
- **Risks**: Capability semantics must match proxy type usage; misuse of global factory/proxy can override each other unexpectedly.
- **Study notes**: `QueryType` differentiates client/server and URL-driven proxy decisions.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy_android.cpp`
- **Purpose**: Android `systemProxyForQuery` implementation via JNI/Android `ProxyInfo`.
- **Important symbols/config**: `Q_APPLICATION_STATIC(ProxyInfoObject)` receiver registration, exclusion-list matching, emits HTTP proxy or `NoProxy`.
- **Dependencies**: Qt JNI wrappers (`QJniObject`, `QtJniTypes`), Android context, Java helper class `org.qtproject.qt.android.network.QtNetwork`.
- **Integration role**: Platform system-proxy adapter for Android builds.
- **Risks**: Exclusion matching behavior depends on URL matching semantics; JNI class/method contract drift can break runtime.
- **Study notes**: Returns only HTTP proxy type from Android `ProxyInfo`.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy_darwin.cpp`
- **Purpose**: macOS/iOS system proxy resolution using CFNetwork/SystemConfiguration, including PAC execution.
- **Important symbols/config**: `isHostExcluded`, `proxyFromDictionary`, PAC callback/runloop flow, protocol-specific and SOCKS/HTTPS fallback composition.
- **Dependencies**: CoreFoundation/CFNetwork APIs, Qt-CF bridge helpers.
- **Integration role**: Apple-platform system proxy backend for `QNetworkProxyFactory::systemProxyForQuery`.
- **Risks**: PAC evaluation complexity and runloop interaction; platform differences (iOS vs macOS) and undocumented iOS proxy dictionary quirks.
- **Study notes**: Handles wildcard/subnet bypass logic and can return multiple ordered proxies.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy_generic.cpp`
- **Purpose**: Generic system-proxy fallback using environment variables (`http_proxy`, `https_proxy`, `ftp_proxy`, `all_proxy`, `no_proxy`).
- **Important symbols/config**: `ignoreProxyFor` suffix/wildcard matching for `no_proxy`; scheme parsing for `socks5`, `socks5h`, `http`.
- **Dependencies**: Environment access (`qgetenv`), `QUrl`.
- **Integration role**: Non-platform-specific proxy source when native APIs/libproxy are unavailable.
- **Risks**: Parser/input-trust sensitivity (file marked critical parser); `no_proxy` matching is domain-suffix based and may surprise users if tokens are ambiguous.
- **Study notes**: Suppresses HTTP proxy for UDP/TCP-server query types by capability intent.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy_libproxy.cpp`
- **Purpose**: Integrates libproxy-based system proxy detection with thread-serialized wrapper.
- **Important symbols/config**: `QLibProxyWrapper` daemon thread + request/reply latch, `isThreadingNeeded` heuristic via `dlsym`, conversion from libproxy URL list to `QNetworkProxy`.
- **Dependencies**: `libproxy` C API (`proxy.h`), POSIX `dlfcn`, Qt threading/event internals.
- **Integration role**: Preferred Unix desktop backend when libproxy is enabled.
- **Risks**: Third-party library thread-safety issues handled heuristically; unsupported proxy schemes are silently skipped; behavior depends on libproxy provider implementation.
- **Study notes**: Always ensures direct (`NoProxy`) fallback is present.

### `sources/desktop/qtbase/src/network/kernel/qnetworkproxy_win.cpp`
- **Purpose**: Windows system proxy backend using WinHTTP + registry/IE settings + PAC/WPAD handling.
- **Important symbols/config**: `QWindowsSystemProxy` cache/watcher, `parseServerList`, bypass evaluation (`<local>`, wildcard, subnet), auto-detect/PAC fallback logic.
- **Dependencies**: WinHTTP, registry APIs, `QNetworkInterface` for local-subnet bypass checks.
- **Integration role**: Main Windows implementation of `QNetworkProxyFactory::systemProxyForQuery`.
- **Risks**: PAC/WPAD can be slow/failure-prone; complex fallback state machine; long URL truncation workaround (2083 chars) may alter lookup results.
- **Study notes**: Filters candidate proxies by required capabilities per query type and deduplicates host/port entries.

