# Research: sources/virtualization-containers/libvirt/tests/nwfilterxml2ebipfirewalltest.c

Source group: `group-029672-7a4a3cc11498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/networkxml2xmlupdatetest.c`
- **Purpose:** Regression tests for `virNetworkDefUpdateSection()` by applying update XML fragments to network XML and comparing formatted output (or expected failure).
- **Important symbols/config:** `testCompareXMLToXMLFiles`, `struct testInfo`, macros `DO_TEST*`; section/command enums like `VIR_NETWORK_SECTION_*` and `VIR_NETWORK_UPDATE_COMMAND_*`; sentinel parent indexes in non-indexed tests.
- **Dependencies:** `network_conf.h` parse/update/format APIs; `testutils.h` file loading and compare helpers.
- **Integration role:** Verifies correctness of incremental network config mutation paths used by API-level network update operations.
- **Risks:** Heavy macro-driven matrix is easy to mis-wire (field ordering mistakes, wrong parent index); false positives if expected files are stale.
- **Study notes:** Focus on section-specific semantics (DHCP host/range, DNS host/TXT/SRV, portgroup, forward iface) and failure-mode coverage patterns.

## FILE: `sources/virtualization-containers/libvirt/tests/networkxmlconftest.c`
- **Purpose:** End-to-end network XML parse/validate/format tests plus dnsmasq config/hostsfile generation checks.
- **Important symbols/config:** `testCompareNetXML2XMLResult` enum for expected failure phase; `testInfo`; `buildCaps()` with dry-run `dnsmasq --version`; `virTestCheckUnusedTestCases`.
- **Dependencies:** `network_conf.h`, `bridge_driver*`, `dnsmasqCaps`, `networkDnsmasqConfContents`, dry-run command framework.
- **Integration role:** Guards network definition lifecycle and generated runtime dnsmasq artifacts against regressions.
- **Risks:** Platform-specific branches (`__linux__`, lo0/lo normalization); capability mocking must stay aligned with production probe behavior.
- **Study notes:** Track two-stage flow: XML→XML pass feeds XML→Conf pass through `info->def` reuse, with fallback parse if prior phase skipped.

## FILE: `sources/virtualization-containers/libvirt/tests/nodedevmdevctltest.c`
- **Purpose:** Tests mdevctl command construction/parsing for mediated devices (create/define/start/stop/modify/autostart/list/JSON parse).
- **Important symbols/config:** `testMdevctlCmd`, `testCommandDryRunCallback` (captures stdin JSON), `nodeDeviceGetMdevctl*` helpers, fake nodedev driver/device tree setup.
- **Dependencies:** Node device driver internals, `vircommand` dry-run, mdevctl command enum/string conversion.
- **Integration role:** Verifies libvirt↔mdevctl CLI contract and JSON payload correctness without executing real mdevctl.
- **Risks:** Mock parent-device topology must match parser/validation expectations; command-line golden files can drift with CLI format changes.
- **Study notes:** Distinguish CREATE/DEFINE paths (stdin JSON expected) from existing-device operations (argv-only assertions).

## FILE: `sources/virtualization-containers/libvirt/tests/nodedevxml2xmltest.c`
- **Purpose:** Round-trip node device XML parse/format tests across many capability/device types.
- **Important symbols/config:** `testCompareXMLToXMLFiles`, manual storage-derived field recomputation, `virNodeDeviceSyncMdevActiveConfig` unless inactive flag set.
- **Dependencies:** `node_device_conf.h` parser/formatter.
- **Integration role:** Ensures node device schema handling remains stable for both active and inactive XML views.
- **Risks:** Derived-field normalization in test can hide parser omissions if expectations rely on computed values.
- **Study notes:** Pay attention to mdev active/inactive output differences and broad hardware coverage (PCI/SCSI/CCW/AP/CSS/etc.).

## FILE: `sources/virtualization-containers/libvirt/tests/nsslinktest.c`
- **Purpose:** Linkage smoke test for libvirt NSS module symbols.
- **Important symbols/config:** Calls `NSS_NAME(gethostbyname)` with dummy args to force symbol resolution.
- **Dependencies:** `libvirt_nss.h`.
- **Integration role:** Catches build/link regressions that may only appear when producing NSS shared objects.
- **Risks:** Runtime behavior is intentionally irrelevant; it only validates linkability.
- **Study notes:** Minimal by design; success indicates symbol wiring is intact.

## FILE: `sources/virtualization-containers/libvirt/tests/nssmock.c`
- **Purpose:** Mock libc file APIs (`open`, `__open_2`, `opendir`, `access`) to redirect NSS lease-dir accesses into test fixtures.
- **Important symbols/config:** `LEASEDIR`, `getrealpath`, `VIR_MOCK_REAL_INIT*`, `WITH_NSS`/`WITH___OPEN_2` conditionals.
- **Dependencies:** mock framework (`virmock.h`), `configmake.h`, libc symbols.
- **Integration role:** Enables deterministic NSS tests without touching real `/var/lib/libvirt/dnsmasq`.
- **Risks:** Interposition correctness is platform/ABI sensitive (`open64`, varargs handling).
- **Study notes:** Redirection only applies to `LEASEDIR` prefix; all other paths pass through unchanged.

## FILE: `sources/virtualization-containers/libvirt/tests/nsstest.c`
- **Purpose:** Functional NSS resolver tests for hostname→IP resolution through libvirt NSS plugin.
- **Important symbols/config:** `testGetHostByName`, expected-status handling (`NSS_STATUS_*`), AF-specific assertions, compile-time split by `LIBVIRT_NSS_GUEST`.
- **Dependencies:** `libvirt_nss.h`, socket address formatting helpers, `VIR_TEST_MOCK("nss")`.
- **Integration role:** Validates resolver output shape/content, including case sensitivity and IPv4/IPv6 behavior.
- **Risks:** Strict ordering checks on returned addresses can make tests brittle if backend ordering semantics change.
- **Study notes:** Success path validates hostent fields deeply, not just return code.

## FILE: `sources/virtualization-containers/libvirt/tests/nwfilterebiptablestest.c`
- **Purpose:** Validates command sequences emitted by nwfilter eb/iptables driver for teardown/apply rule operations.
- **Important symbols/config:** Large expected command strings (`VIR_NWFILTER_NEW_RULES_TEARDOWN`), driver entry points (`allTeardown`, `tearOldRules`, etc.), dry-run command capture.
- **Dependencies:** `nwfilter_ebiptables_driver.h`, `vircommand` dry-run, `VIR_TEST_MOCK("virfirewall")`.
- **Integration role:** Protects firewall rule orchestration logic and chain naming transitions.
- **Risks:** Golden-string tests are sensitive to harmless formatting/order refactors.
- **Study notes:** Compare tests by scenario intent: remove old/new rules, apply basic, DHCP-only, drop-all.

## FILE: `sources/virtualization-containers/libvirt/tests/nwfilterxml2ebipfirewalltest.c`
- **Purpose:** Converts nwfilter XML (with includes/vars) into instantiated rules and verifies generated eb/iptables command output.
- **Important symbols/config:** `virNWFilterInst` aggregation, recursive include expansion (`virNWFilterDefToInst`), default variable injection, `testRemoveCommonRules`.
- **Dependencies:** nwfilter parser/instantiation APIs, ebiptables driver, QEMU-style dry-run command capture.
- **Integration role:** End-to-end XML policy→firewall command regression coverage on Linux.
- **Risks:** Manual common-rule stripping relies on substring matching; include recursion/var merge correctness is critical.
- **Study notes:** The test intentionally subtracts boilerplate rules to keep per-case fixture files focused.

## FILE: `sources/virtualization-containers/libvirt/tests/nwfilterxml2xmltest.c`
- **Purpose:** Round-trip nwfilter XML parse/format tests, including expected parse failures.
- **Important symbols/config:** `expect_warning` flag (really expected parse error path), `DO_TEST` matrix for valid/invalid samples.
- **Dependencies:** `nwfilter_conf.h`, test file pairs in `nwfilterxml2xmlin/out`.
- **Integration role:** Guards parser/formatter behavior and legacy quirks compatibility.
- **Risks:** Naming (`expect_warning`) may confuse intent vs actual behavior (parse failure expected).
- **Study notes:** Includes explicit “quirks” case preserving historical non-schema-conformant behavior.

## FILE: `sources/virtualization-containers/libvirt/tests/objecteventtest.c`
- **Purpose:** Exercises libvirt object lifecycle event delivery for domains, networks, storage pools, and node devices.
- **Important symbols/config:** old/new event registration APIs, per-object vs global callbacks, counters, timeout watchdog.
- **Dependencies:** libvirt test driver (`test:///default`), event loop (`virEventRegisterDefaultImpl`), object create/define/start/stop APIs.
- **Integration role:** Verifies event API semantics and callback dispatch consistency across object types and connections.
- **Risks:** Event timing/order assumptions; cleanup robustness is vital to avoid cross-test interference.
- **Study notes:** Mixed old/new domain API test is key for compatibility behavior (triple callback expectation).

## FILE: `sources/virtualization-containers/libvirt/tests/openvzutilstest.c`
- **Purpose:** Tests OpenVZ config parsing helpers and conversion of network config into domain interface XML.
- **Important symbols/config:** `openvzLocateConfFile` override, `openvzReadConfigParam`, `openvzReadNetworkConf`, expected domain XML literal.
- **Dependencies:** OpenVZ driver config/caps/XML option setup (`openvz_conf.h`).
- **Integration role:** Regression guard for legacy OpenVZ config ingestion path.
- **Risks:** Depends on fixture quirks; driver object init/free correctness matters in test to avoid leaks.
- **Study notes:** `WITH_OPENVZ` gated; otherwise test skips.

## FILE: `sources/virtualization-containers/libvirt/tests/openvzutilstest.conf`
- **Purpose:** Fixture input for OpenVZ utility tests.
- **Important symbols/config:** Contains keys exercised by tests (`OSTEMPLATE`, `IP_ADDRESS`, `NETIF`) plus many unrelated sample limits.
- **Dependencies:** Consumed by `openvzutilstest.c`.
- **Integration role:** Provides deterministic config parsing source.
- **Risks:** `NETIF` appears unterminated; likely intentional for parser behavior/legacy realism, but easy to misinterpret as accidental corruption.
- **Study notes:** Derived from archived real-world sample; useful for compatibility-oriented parsing.

## FILE: `sources/virtualization-containers/libvirt/tests/permitted_file_access.txt`
- **Purpose:** Regex-based allowlist describing external file/path accesses permitted during tests.
- **Important symbols/config:** Format supports optional `action`, `progname`, `testname`; includes broad dummy wildcard example.
- **Dependencies:** Consumed by test harness access auditing logic.
- **Integration role:** Prevents unintended host-file interactions while permitting known exceptions.
- **Risks:** Over-broad patterns can mask sandbox leaks; dummy wildcard line is explicitly dangerous.
- **Study notes:** Keep entries narrowly scoped (path+action+test) when extending.

## FILE: `sources/virtualization-containers/libvirt/tests/pkix_asn1_tab.c`
- **Purpose:** Embedded static ASN.1 schema table (`pkix_asn1_tab`) for PKIX-related structures.
- **Important symbols/config:** `const asn1_static_node pkix_asn1_tab[]`; marked as sourced from GnuTLS.
- **Dependencies:** `libtasn1.h`.
- **Integration role:** Data module likely linked where ASN.1 decoding/encoding tests require PKIX grammar.
- **Risks:** Generated/static table is hard to review manually; upstream sync errors are easy to miss.
- **Study notes:** Treat as vendor-derived data blob, not hand-maintained logic.

## FILE: `sources/virtualization-containers/libvirt/tests/qemuagenttest.c`
- **Purpose:** Extensive unit tests for QEMU guest agent command wrappers and response parsing.
- **Important symbols/config:** Per-feature tests (`FSFreeze`, `Shutdown`, `CPU`, `Users`, `OSInfo`, `GetDisks`, etc.); custom monitor handlers for event/timeout simulation.
- **Dependencies:** QEMU monitor test harness, qemu agent API (`hypervisor/qemu_agent.h`), typed parameter helpers, real caps injection for XML parsing.
- **Integration role:** Validates JSON command construction, error handling, event behavior, and data mapping to libvirt structures.
- **Risks:** Large hardcoded JSON fixtures; strict ordering/field expectations may break on benign parsing reorder changes.
- **Study notes:** Timeout test intentionally last; many tests rely on `qemuMonitorTestAddAgentSyncResponse` sequencing discipline.

## FILE: `sources/virtualization-containers/libvirt/tests/qemublocktest.c`
- **Purpose:** Comprehensive tests for QEMU block layer translation/validation workflows: XML↔JSON props, schema validation, image-create props, bitmap/checkpoint/backup actions.
- **Important symbols/config:** Core structs (`testQemuDiskXMLToJSONData`, bitmap test data), schema path lookups (`blockdev-add`, `blockdev-create`), fake chain builders, extensive macro-driven case matrix.
- **Dependencies:** QEMU block APIs, QAPI schema loaders, capabilities parsing, storage source/domain disk parsers, backup/checkpoint helpers.
- **Integration role:** Central regression suite for libvirt’s block job orchestration and QMP payload generation correctness.
- **Risks:** Very broad surface area; fixture drift and schema-version coupling can cause high maintenance cost.
- **Study notes:** Distinguish three validation layers: parse/convert success, QAPI schema conformance, golden-file command/action comparison.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiestest.c`
- **Purpose:** Replays monitor reply fixtures to probe QEMU capabilities and compares cached capability XML output; also tests deep-copy behavior.
- **Important symbols/config:** `testQemuCapsIterate(".replies")`, `testQemuCaps`, `testQemuCapsCopy`, HVF probe override via global `isHVF`.
- **Dependencies:** monitor replay harness, qemu caps internals, process monitor init helpers.
- **Integration role:** Ensures capability probing and cache serialization remain stable across versions/architectures.
- **Risks:** Probe logic tied to fixture command ordering; synthetic microcode version generation is test-only behavior that must stay reproducible.
- **Study notes:** Includes optional TCG secondary probing path when accelerator capabilities indicate it.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucaps2xmlmock.c`
- **Purpose:** Test mock overriding `virFileExists` to force `/dev/kvm` presence.
- **Important symbols/config:** `virFileExists()` returns true for `/dev/kvm`, fallback to `access()`.
- **Dependencies:** Used via preload mock in caps-to-XML tests.
- **Integration role:** Stabilizes capability generation that depends on KVM device detection.
- **Risks:** Narrow override; if future tests need more mocked paths this may become insufficient.
- **Study notes:** Minimal targeted behavioral shim.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucaps2xmltest.c`
- **Purpose:** Converts legacy/simple qemu capability-flag XML inputs into full host capabilities XML and compares expected output.
- **Important symbols/config:** `testQemuGetCaps` (`/qemuCaps/flag` parsing), `virQEMUCapsInitGuestFromBinary`, iteration via `testQemuCapsIterate(".xml")`.
- **Dependencies:** qemu capabilities APIs, generic `virCaps` formatting.
- **Integration role:** Validates transformation from qemu feature flags to host/guest capabilities exposure.
- **Risks:** Unknown flag names fail hard; output strongly tied to capability formatter behavior.
- **Study notes:** Complementary to `qemucapabilitiestest.c`: this one starts from caps XML fixtures, not monitor reply traces.

