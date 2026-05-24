# Research: sources/virtualization-containers/libvirt/tests/virnwfilterbindingxml2xmltest.c

Source group: `group-029677-3e0a131e4f90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virnetdaemonmock.c`
- **Purpose:** Makes daemon tests deterministic by overriding `time()` to always return `1234567890` on non-Windows.
- **Key symbols/config:** `time(time_t *t)` mock; `#ifndef WIN32` guard.
- **Dependencies/integration:** Preloaded by tests needing stable timestamped JSON/state.
- **Risks/study notes:** Global symbol override can affect any code in-process; useful to trace timestamp-sensitive expectations in restart JSON fixtures.

### `sources/virtualization-containers/libvirt/tests/virnetdaemontest.c`
- **Purpose:** Validates `virNetDaemon`/`virNetServer` exec-restart state save/restore via JSON, including services/clients/auth modes.
- **Key symbols/config:** `testCreateServer`, `testGenerateJSON`, `testExecRestart`, `testNewServerPostExecRestart`; `VIR_GENERATE_JSON`; `EXEC_RESTART_TEST*` macros; built only with `!WIN32 && WITH_JSON`.
- **Dependencies/integration:** Uses `rpc/virnetdaemon.h`, socketpairs, file fixtures under `virnetdaemondata/`, and preload mock `VIR_TEST_MOCK("virnetdaemon")`.
- **Risks:** Assumes FDs `100..103` are free; fixture comparison is brittle to serialization/schema changes; host IPv4/IPv6 availability affects generation path.
- **Study notes:** This is the main reference for libvirt RPC daemon restart compatibility behavior and failure-mode expectations.

### `sources/virtualization-containers/libvirt/tests/virnetdevbandwidthmock.c`
- **Purpose:** Forces privilege checks to pass by mocking `getuid()/geteuid()` as root.
- **Key symbols/config:** `uid_t geteuid(void)`, `uid_t getuid(void)` return `0`.
- **Dependencies/integration:** Used by bandwidth command-generation tests via preload.
- **Risks/study notes:** Can mask non-root behavior bugs; intended only for deterministic test environment.

### `sources/virtualization-containers/libvirt/tests/virnetdevbandwidthtest.c`
- **Purpose:** Verifies bandwidth XML parsing and generated command sequences for Linux `tc` and Open vSwitch QoS paths.
- **Key symbols/config:** `testVirNetDevBandwidthParse`, `testVirNetDevBandwidthSet`, `DO_TEST_SET`; dry-run capture via `virCommandDryRunToken`.
- **Dependencies/integration:** `virnetdevbandwidth.h`, `virnetdevopenvswitch.h`, `netdev_bandwidth_conf.c`, mock preload `virnetdevbandwidth`.
- **Risks:** Exact command-string assertions are sensitive to formatting/order changes; includes edge cases up to `4294967295`.
- **Study notes:** Good map of unit conversions and flag interactions (`DIR_SWAPPED`, `CLEAR_ALL`, `HIERARCHICAL_CLASS`).

### `sources/virtualization-containers/libvirt/tests/virnetdevmock.c`
- **Purpose:** Redirects network sysfs lookups and no-ops VF config save/set to isolate `virnetdev` tests from host.
- **Key symbols/config:** `NET_DEV_TEST_DATA_PREFIX`; overrides `virNetDevSysfsFile`, `virNetDevSaveNetConfig`, `virNetDevSetNetConfig` on Linux.
- **Dependencies/integration:** Feeds `virnetdevtest.c` with fixture-backed pseudo-sysfs.
- **Risks/study notes:** Always-success stubs may hide real error propagation paths.

### `sources/virtualization-containers/libvirt/tests/virnetdevopenvswitchtest.c`
- **Purpose:** Tests OVS-specific interface stats parsing, escaped name handling, and QoS set/clear command construction.
- **Key symbols/config:** `testInterfaceParseStats`, `testNameEscape`, `testVirNetDevOpenvswitchInterfaceSetQos`, `...ClearQos`; static fake `vm_id`.
- **Dependencies/integration:** Uses dry-run command buffer; fixtures in `virnetdevopenvswitchdata/`; preload mock `virnetdevbandwidth`.
- **Risks/study notes:** String-level command assertions are strict; especially valuable for shell-escaping regression detection.

### `sources/virtualization-containers/libvirt/tests/virnetdevtest.c`
- **Purpose:** Validates link info retrieval and SR-IOV VF operations/error handling (`SetVfMac`, `SetVfVlan`, `SetVfConfig`).
- **Key symbols/config:** Linux-only; extra VF-path tests only with `WITH_LIBNL`; function-pointer trampolines to real symbols via `virmock`.
- **Dependencies/integration:** Uses `virnetdevpriv.h`, mock preload `virnetdev`, fixture sysfs.
- **Risks:** Behavior matrix is encoded by interface-name strings; easy to miss new errno semantics if core code changes.
- **Study notes:** Strong reference for expected retry/failure behavior on MAC/VLAN set combinations.

### `sources/virtualization-containers/libvirt/tests/virnetmessagetest.c`
- **Purpose:** Byte-accurate tests for RPC network message header/payload encode/decode (including error payload and stream payload).
- **Key symbols/config:** `testMessageHeaderEncode/Decode`, `testMessagePayloadEncode/Decode`, `testMessagePayloadStreamEncode`.
- **Dependencies/integration:** `rpc/virnetmessage.h`, XDR (`xdr_virNetMessageError`), `virTestDifferenceBin`.
- **Risks/study notes:** Golden byte arrays are highly sensitive to protocol layout changes; ideal for wire-compat regression checks.

### `sources/virtualization-containers/libvirt/tests/virnetserverclientmock.c`
- **Purpose:** Mocks identity-related socket/user/group/SELinux and timeout registration behavior.
- **Key symbols/config:** Overrides `virEventAddTimeout`, `virNetSocketGetUNIXIdentity`, `virGetUserName`, `virGetGroupName`, `virNetSocketGetSELinuxContext`.
- **Dependencies/integration:** Consumed by `virnetserverclienttest.c`.
- **Risks/study notes:** Deterministic fake identity values underpin assertions (`uid=666`, `gid=7337`, etc.).

### `sources/virtualization-containers/libvirt/tests/virnetserverclienttest.c`
- **Purpose:** Ensures `virNetServerClientGetIdentity()` populates expected identity fields.
- **Key symbols/config:** `testIdentity`; Linux/Unix path (`#ifndef WIN32`); preload mock `virnetserverclient`.
- **Dependencies/integration:** Builds a UNIX socketpair client and checks username/UID/group/GID/SELinux context.
- **Risks/study notes:** Primarily integration coverage between client identity extraction and `virIdentity` getters.

### `sources/virtualization-containers/libvirt/tests/virnetsockettest.c`
- **Purpose:** Broad socket subsystem test suite: TCP/IPv4/IPv6/UNIX accept paths, address strings, command-backed sockets, SSH command construction/escaping.
- **Key symbols/config:** `checkProtocols`, `testSocketAccept`, `testSocketUNIXAddrs`, `testSocketCommand*`, `testSocketSSH`; gated by `WITH_IFADDRS_H` and platform macros.
- **Dependencies/integration:** `rpc/virnetsocket.h`, `rpc/virnetclient.h`, event loop callbacks, temp UNIX sockets, thread client helper.
- **Risks:** Environment-dependent protocol availability; command-string expectations are escape-sensitive; can be flaky if host/network assumptions differ.
- **Study notes:** Canonical source for expected `virNetClientSSHHelperCommand` output variants and quoting rules.

### `sources/virtualization-containers/libvirt/tests/virnettlscontexttest.c`
- **Purpose:** Validates TLS context initialization certificate sanity checks (CA/server/client cert constraints, EKU/KU/basic constraints, time validity, chain files).
- **Key symbols/config:** `testTLSContextInit`, large macro-generated cert matrix (`TLS_ROOT_REQ`, `TLS_CERT_REQ`, `DO_CTX_TEST`); `GNUTLS_FORCE_FIPS_MODE=2`.
- **Dependencies/integration:** `virnettlshelpers.*`, `rpc/virnettlscontext.h`; active only with GnuTLS+libtasn1 and non-Windows.
- **Risks:** Version-conditional expectations (`GNUTLS_VERSION_*`); huge matrix can be hard to maintain.
- **Study notes:** Best map of libvirt’s certificate policy assumptions at context-load time.

### `sources/virtualization-containers/libvirt/tests/virnettlshelpers.c`
- **Purpose:** Test-only X.509 certificate generator/utilities for TLS tests.
- **Key symbols/config:** Global fixed `PRIVATE_KEY`; `testTLSInit/Cleanup`; `testTLSGenerateCert`; manual ASN.1 extension encoding for constraints/usage/purpose.
- **Dependencies/integration:** GnuTLS, libtasn1, virFile/virSocketAddr helpers; shared by TLS context/session tests.
- **Risks:** Intentionally “not production-grade” cert generation; extensive `abort()` on failures; writes temp key/cert files.
- **Study notes:** Explains why tests can precisely control criticality bits that high-level GnuTLS helpers hardcode.

### `sources/virtualization-containers/libvirt/tests/virnettlshelpers.h`
- **Purpose:** Declares TLS test certificate request schema and helper APIs.
- **Key symbols/config:** `struct testTLSCertReq` fields for DN/SAN, constraints, key usage/purpose, start/expiry offsets.
- **Dependencies/integration:** Included by TLS context/session tests.
- **Risks/study notes:** Central contract for generated-cert behavior; changes ripple across large macro-driven matrices.

### `sources/virtualization-containers/libvirt/tests/virnettlssessiontest.c`
- **Purpose:** Tests post-handshake peer certificate validation in real TLS sessions over socketpair.
- **Key symbols/config:** `testTLSSessionInit`; handshake loop with nonblocking FDs; `DO_SESS_TEST*`; wildcard DN matching inputs.
- **Dependencies/integration:** Uses `virNetTLSContext*`, `virNetTLSSession*`, `virnettlshelpers`; GnuTLS+tASN1 gating.
- **Risks:** Single-thread handshake loop can hide concurrency issues; test macro sets cert offsets with `so` for both start/expire (worth auditing for intended coverage).
- **Study notes:** Complements context tests by exercising runtime peer validation (hostname/SAN/wildcards/CA mismatch).

### `sources/virtualization-containers/libvirt/tests/virnetworkportxml2xmltest.c`
- **Purpose:** Round-trip parse/format regression tests for network port XML definitions.
- **Key symbols/config:** `testCompareXMLToXMLFiles`, `DO_TEST(...)` over fixture names.
- **Dependencies/integration:** `virnetworkportdef.h`; fixture dir `virnetworkportxml2xmldata`.
- **Risks/study notes:** Strict XML canonical formatting expectations; useful when touching parser/formatter.

### `sources/virtualization-containers/libvirt/tests/virnumamock.c`
- **Purpose:** Sysfs-backed mock for NUMA queries used in tests.
- **Key symbols/config:** `SYSFS_SYSTEM_PATH`, cached `numa_avail`, overrides `virNuma*` APIs including node memory/pages/cpu mapping.
- **Dependencies/integration:** Uses `virfile`, `virstring`, `virBitmap`; meant to cooperate with mocked `/sys/devices/system`.
- **Risks:** `virNumaIsAvailable()` aborts if NUMA unavailable in mock tree; several functions return synthetic values, not kernel-accurate behavior.
- **Study notes:** Good for deterministic topology tests but not for validating real NUMA semantics.

### `sources/virtualization-containers/libvirt/tests/virnwfilterbindingxml2xmltest.c`
- **Purpose:** Round-trip parse/format tests for nwfilter binding XML.
- **Key symbols/config:** `testCompareXMLToXMLFiles`, `DO_TEST("simple"|"filter-vars")`.
- **Dependencies/integration:** `virnwfilterbindingdef.h`; fixture dir `virnwfilterbindingxml2xmldata`.
- **Risks/study notes:** Same strict-format brittleness as other xml2xml suites; catches parser/formatter drift.

### `sources/virtualization-containers/libvirt/tests/virpcimock.c`
- **Purpose:** High-fidelity fake sysfs/dev PCI environment with driver bind/unbind/probe semantics and VFIO IOMMU-group behavior.
- **Key symbols/config:** Path redirection (`SYSFS_PCI_PREFIX`, etc.), fd callback table on `close()`, device/driver models, `init_env()`, mock wrappers for `access/open/__open_2/close/opendir/virFileCanonicalizePath`.
- **Dependencies/integration:** Used via preload by PCI tests; can use `LIBVIRT_FAKE_ROOT_DIR`; includes `virmockstathelpers.c`.
- **Risks:** Complex stateful emulation with many side effects; test order dependence; close-triggered write semantics are subtle; easy to desync from real kernel behavior.
- **Study notes:** Core infrastructure for deterministic PCI attach/detach/driver tests in libvirt.

### `sources/virtualization-containers/libvirt/tests/virpcitest.c`
- **Purpose:** Integration tests for `virpci` device lifecycle (new/detach/reset/reattach/unbind/assignability) plus VPD retrieval.
- **Key symbols/config:** `testVirPCIDevice*` family; persistent ordered test sequence; driver expectation checks.
- **Dependencies/integration:** Linux-only; relies on preload `virpci` mock environment.
- **Risks:** Explicitly stateful between tests (“changes are persistent”); reordering can break assumptions.
- **Study notes:** Good behavioral reference for vfio stub-driver workflows and driver restoration paths.

### `sources/virtualization-containers/libvirt/tests/virpcivpdtest.c`
- **Purpose:** Unit tests for PCI VPD resource structures, keyword handling, validation helpers, and parser robustness across valid/invalid VPD blobs.
- **Key symbols/config:** `testPCIVPDResourceBasic`, `...CustomCompareIndex`, `...UpsertValue`, `...IsValidTextValue`, `...Parse*`; many byte-array fixtures/macros.
- **Dependencies/integration:** Linux-only; `virpcivpd.h` + private API; anonymous file helper for raw binary parsing.
- **Risks:** Parser intentionally tolerates some invalid fields; distinction between fatal vs skipped-invalid cases is nuanced.
- **Study notes:** Authoritative test spec for libvirt VPD parsing strictness and gracefulness.

### `sources/virtualization-containers/libvirt/tests/virpolkittest.c`
- **Purpose:** Tests polkit authorization decision handling by mocking DBus `CheckAuthorization` replies.
- **Key symbols/config:** `VIR_MOCK_WRAP_RET_ARGS(g_dbus_connection_call_sync, ...)`; tests for success/deny/challenge/cancel/details.
- **Dependencies/integration:** ELF-only preload mock `virgdbus`; `virPolkitCheckAuth`.
- **Risks/study notes:** Asserts specific libvirt error-domain/code/message behavior; sensitive to auth error wording changes.

### `sources/virtualization-containers/libvirt/tests/virportallocatormock.c`
- **Purpose:** Simulates socket/bind behavior and occupied ports for port allocator tests.
- **Key symbols/config:** Overrides `socket()` and `bind()`; env `LIBVIRT_TEST_IPV4ONLY`; marks selected ports as `EADDRINUSE`.
- **Dependencies/integration:** Linux + `RTLD_NEXT`; preload by port allocator tests.
- **Risks/study notes:** Host IPv6 detection changes branch behavior; only approximates kernel port-binding semantics.

### `sources/virtualization-containers/libvirt/tests/virportallocatortest.c`
- **Purpose:** Validates allocator port acquisition ordering, exhaustion, and released-port reuse in dual-stack and IPv4-only modes.
- **Key symbols/config:** `testAllocAll`, `testAllocReuse`; uses range `5900..59xx`; sets `LIBVIRT_TEST_IPV4ONLY` for second pass.
- **Dependencies/integration:** Requires preload `virportallocator` mock.
- **Risks/study notes:** Strongly tied to mock’s “busy port” map; expected sequence documents allocator search behavior.

### `sources/virtualization-containers/libvirt/tests/virprocessmock.c`
- **Purpose:** Stubs memlock get/set process helpers to always succeed with zero lock limit.
- **Key symbols/config:** `virProcessGetMaxMemLock`, `virProcessSetMaxMemLock`.
- **Dependencies/integration:** Used by tests that need process control calls to be inert.
- **Risks/study notes:** Masks memlock permission/resource-limit failures.

### `sources/virtualization-containers/libvirt/tests/virprocessstattest.c`
- **Purpose:** Tests `/proc` stat parsing robustness, including complex command names with spaces/parentheses/newlines.
- **Key symbols/config:** `test_virProcessGetStat`; `virFileWrapperAddPrefix` redirects `/proc/self/` or `/proc/-1/task/-1/` to fixtures.
- **Dependencies/integration:** `virprocess.h`, `virfilewrapper.h`, fixture dir `virprocessstatdata`.
- **Risks/study notes:** Good guard against tokenization bugs in `comm` extraction and field counting.

### `sources/virtualization-containers/libvirt/tests/virrandommock.c`
- **Purpose:** Makes randomness deterministic for tests.
- **Key symbols/config:** `virRandomBytes` fills incremental bytes; `virRandomBits` returns masked `0x0706050403020100`; non-Windows only.
- **Dependencies/integration:** Preloaded where reproducible random output is required.
- **Risks/study notes:** Any test assuming cryptographic-quality randomness would be invalid under this mock; ideal for stable expected outputs.

