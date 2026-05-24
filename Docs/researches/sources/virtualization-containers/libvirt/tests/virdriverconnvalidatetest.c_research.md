# Research: sources/virtualization-containers/libvirt/tests/virdriverconnvalidatetest.c

Source group: `group-029676-ca32a0a5474e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircgrouptest.c`
- Purpose: Large Linux-only regression suite for `vircgroup` detection, creation, controller availability, and stats APIs across legacy/unified/hybrid/systemd layouts.
- Important symbols/config: `validateCgroup()`, `ENSURE_ERRNO`, `initFakeFS()/cleanupFakeFS()`, many fixed expected mount/placement arrays, `VIR_CGROUP_MOCK_MODE`, `VIR_CGROUP_MOCK_FILENAME`, `VIR_TEST_MAIN_PRELOAD(..., VIR_TEST_MOCK("vircgroup"))`.
- Dependencies: `vircgrouppriv.h`, `virhostcpu.h`, test fake-root helpers, GLib auto-cleanup, mock proc/cgroup fixture files under `vircgroupdata`.
- Integration role: Verifies behavior of libvirt cgroup abstraction that drivers rely on for CPU/memory/blkio accounting and partition path handling.
- Risks: Extremely fixture-sensitive (expected controller bitmasks, exact mount strings, expected CPU count `160`); can break when controller enums or parsing semantics evolve.
- Study notes: Focus first on `mymain()` scenario matrix, then `testCgroupNew*` path rules, then stats tests (`virCgroupGetPercpuStats`, memory, blkio).

### `sources/virtualization-containers/libvirt/tests/virconftest.c`
- Purpose: Tests `virConf` parser/serializer roundtrip and typed getters for int/uint/llong/size/bool/string/list.
- Important symbols/config: `testConfRoundTrip`, `virConfReadFile/ReadString`, `virConfWriteMem`, `virConfGetValue*` APIs.
- Dependencies: `virconf.h`, `testutils.h`, fixture files under `virconfdata`.
- Integration role: Protects config-file compatibility and typed access semantics used by daemon/driver config consumers.
- Risks: Implicit type expectations are strict; parser behavior changes (numeric classification or newline handling) will cascade into failures.
- Study notes: Roundtrip tests validate formatting stability; parse tests validate conversion/error paths (wrong type retrieval must fail).

### `sources/virtualization-containers/libvirt/tests/vircryptotest.c`
- Purpose: Verifies hash and symmetric crypto helper behavior.
- Important symbols/config: `testCryptoHash`, `testCryptoEncrypt`, `testCryptoDecrypt`; known hash vectors; fixed AES256-CBC ciphertext; `VIR_TEST_MAIN_PRELOAD(..., VIR_TEST_MOCK("virrandom"))`.
- Dependencies: `vircrypto.h`, `virrandom.h`, deterministic mock random provider.
- Integration role: Guards utility crypto routines used by higher-level secure operations.
- Risks: Without deterministic random mock, ciphertext checks would be nondeterministic; algorithm implementation changes break fixed vectors.
- Study notes: Key point is deterministic key/IV generation via mock, not real entropy.

### `sources/virtualization-containers/libvirt/tests/virdnsmasqmock.c`
- Purpose: Minimal mock for binary lookup in tests needing dnsmasq discovery.
- Important symbols/config: overrides `virFindFileInPath()`, returns `/usr/sbin/dnsmasq` only for `"dnsmasq"`.
- Dependencies: `virfile.h` interface contract.
- Integration role: Isolates tests from host PATH/environment.
- Risks: Any code path expecting additional binaries will get `NULL`.
- Study notes: This is a targeted shim, not a general command resolver.

### `sources/virtualization-containers/libvirt/tests/virdriverconnvalidatetest.c`
- Purpose: Tests URI path privilege validation logic in driver layer.
- Important symbols/config: `virConnectValidateURIPath()`, matrix over `uriPath`, `entityName`, `privileged`.
- Dependencies: `driver.h`, `testutils`.
- Integration role: Ensures connection endpoint policy (`/system` vs `/session`) is enforced consistently.
- Risks: Hardcoded policy assumptions (e.g., qemu/vbox privileged `/session` allowance) must stay aligned with driver rules.
- Study notes: Compact policy-table style test; easy to extend with new entities.

### `sources/virtualization-containers/libvirt/tests/virdrivermoduletest.c`
- Purpose: Checks dynamic driver module loading and register-function invocation.
- Important symbols/config: `virDriverLoadModule(module, regfunc, true)`, compile-time feature gates (`WITH_QEMU`, etc.).
- Dependencies: `driver.h`, build feature macros.
- Integration role: Smoke test for modular driver registration plumbing.
- Risks: Coverage varies by build options; missing module symbols or renamed register entrypoints fail quickly.
- Study notes: `TEST_FULL("storage", "storageRegisterAll")` is the notable non-default register name.

### `sources/virtualization-containers/libvirt/tests/virendiantest.c`
- Purpose: Validates endian buffer read helpers for 16/32/64-bit BE/LE and unaligned access.
- Important symbols/config: `virReadBufInt{16,32,64}{BE,LE}` on `char[]` and `unsigned char[]`.
- Dependencies: `virendian.h`.
- Integration role: Protects low-level binary parsing utilities used across subsystems.
- Risks: Architecture/compiler UB around unaligned access would surface here.
- Study notes: Tests deliberately include signed-char high-bit bytes to catch sign-extension mistakes.

### `sources/virtualization-containers/libvirt/tests/virerrortest.c`
- Purpose: Validates global error message catalog shape and format placeholders.
- Important symbols/config: `virErrorMsg()`, `virErrorTestMsgFormatInfoOne()`, iterates `1..VIR_ERR_NUMBER_LAST-1`.
- Dependencies: private `virerrorpriv.h`.
- Integration role: Enforces consistency of user-visible error strings and `%1$s` formatting expectations.
- Risks: New error IDs without both variants (`info`/`noinfo`) or wrong format specifiers break test.
- Study notes: Strictly rejects stray `%` in no-info strings and multiple `%1$s` in info strings.

### `sources/virtualization-containers/libvirt/tests/virfilecachemock.c`
- Purpose: Mock `unlink()` to always succeed for file-cache tests.
- Important symbols/config: global `unlink(const char *) { return 0; }`.
- Dependencies: link-preload override behavior.
- Integration role: Decouples cache tests from real filesystem deletion failure modes.
- Risks: Can mask real unlink-path bugs if reused too broadly.
- Study notes: Intentionally tiny; paired with `virfilecachetest.c`.

### `sources/virtualization-containers/libvirt/tests/virfilecachetest.c`
- Purpose: Exercises generic `virFileCache` object lifecycle (load/validate/refresh/save).
- Important symbols/config: custom object `testFileCacheObj`, handlers `isValid/newData/loadFile/saveFile`, per-test priv state tracking `dataSaved`.
- Dependencies: `virfilecache.h`, `virObject` class system, fixture dir `virfilecachedata`.
- Integration role: Verifies cache abstraction used by components caching parsed disk files.
- Risks: Coupled to SHA256-based filename convention and mock unlink behavior.
- Study notes: Three core scenarios: valid cache hit (no save), invalid cache refresh (save), missing cache create (save).

### `sources/virtualization-containers/libvirt/tests/virfilemock.c`
- Purpose: Linux mock layer for filesystem/mount probing used by `virfile` tests.
- Important symbols/config: wraps `setmntent`, `statfs`, `realpath`, `access`; env `LIBVIRT_MTAB`; synthetic fs-type mapping to magic constants.
- Dependencies: `virmock.h`, `mntent`, `statfs`.
- Integration role: Makes shared-filesystem detection deterministic from fixture mount tables.
- Risks: Path canonicalization and mount-type mapping are simplified; unknown fs defaults to ext4.
- Study notes: `access(F_OK)` intentionally fakes non-existence to force parent-mount lookup path.

### `sources/virtualization-containers/libvirt/tests/virfiletest.c`
- Purpose: Comprehensive tests for `virfile` helpers: mount subtree scanning, path sanitization, sparse-file extent detection, shared-FS detection and override.
- Important symbols/config: `virFileGetMountSubtree*`, `virFileSanitizePath`, `virFileInData`, `virFileIsSharedFS`, `virFileIsSharedFSOverride`; env `LIBVIRT_MTAB`.
- Dependencies: Linux hole-punch support (`fallocate`, `SEEK_HOLE/DATA`), preloaded `virfile` mock on Linux.
- Integration role: Protects storage/path semantics frequently used by drivers and migration code.
- Risks: Feature-gated behavior by platform/filesystem; tests can skip or vary when hole support differs.
- Study notes: Sanitization intentionally preserves URI-like `gluster://` paths while normalizing local paths.

### `sources/virtualization-containers/libvirt/tests/virfilewrapper.c`
- Purpose: Test-only global syscall wrapper for path-prefix redirection across file/process APIs.
- Important symbols/config: prefix/override arrays; `virFileWrapperAddPrefix/RemovePrefix/ClearPrefixes`; wrappers for `open`, `fopen`, `access`, `opendir`, `execv/e`.
- Dependencies: `dlsym` via `virmock.h`; includes `virmockstathelpers.c` for stat-family redirection.
- Integration role: Enables tests to remap `/sys/...` and similar absolute paths to fixture trees without changing production code.
- Risks: Global mutable override list is process-wide and order-sensitive; thread safety not addressed.
- Study notes: Prefix matching uses `STRSKIP` and concatenation, so longest-prefix behavior is insertion-order dependent.

### `sources/virtualization-containers/libvirt/tests/virfilewrapper.h`
- Purpose: Public test header exposing prefix redirection API.
- Important symbols/config: declarations for `AddPrefix`, `RemovePrefix`, `ClearPrefixes`.
- Dependencies: used by tests that need filesystem path virtualization.
- Integration role: Interface boundary for wrapper-based test setup/teardown.
- Risks: No ownership/lifetime annotations; callers must pass stable strings.
- Study notes: Small but central for sysfs-mocking patterns (see `virhostcputest.c`).

### `sources/virtualization-containers/libvirt/tests/virfirewallmock.c`
- Purpose: Mock firewalld detection routine.
- Important symbols/config: `virFirewallDIsRegistered()` returns `-2`.
- Dependencies: `virfirewalld.h` contract.
- Integration role: Forces predictable non-firewalld state for firewall tests.
- Risks: Encodes one specific return convention; if semantics change, callers/tests may diverge.
- Study notes: Keeps `virfirewalltest` focused on iptables backend logic.

### `sources/virtualization-containers/libvirt/tests/virfirewalltest.c`
- Purpose: Extensive Linux firewall transaction engine tests (grouping, rule deletion, ignore-fail, rollback, query callbacks, private chain setup).
- Important symbols/config: `virFirewall*` API, dry-run hooks (`virCommandSetDryRun`), rollback flags (`VIR_FIREWALL_ROLLBACK_INHERIT_PREVIOUS`), `iptablesSetupPrivateChains`.
- Dependencies: `virfirewall.h`, `vircommandpriv.h`, optional `network_iptables.h` (`WITH_NETWORK`).
- Integration role: Validates command sequencing and error-handling behavior before real firewall mutation.
- Risks: String-exact command expectations are brittle to option ordering/format changes.
- Study notes: Query-callback tests are key for stateful transactions that inspect rule tables mid-apply.

### `sources/virtualization-containers/libvirt/tests/virgdbusmock.c`
- Purpose: Stub/mock GDBus sync API calls for tests that must avoid real bus traffic.
- Important symbols/config: `VIR_MOCK_STUB_RET_ARGS` for bus/address/connection helpers; `VIR_MOCK_LINK_RET_ARGS` forwards call_sync variants to test-provided wrappers.
- Dependencies: GLib GIO, `virmock.h` macro framework.
- Integration role: Provides deterministic DBus behavior scaffolding.
- Risks: Returns sentinel pointers (`0x1`) and assumes callers only check non-NULL.
- Study notes: Distinguishes full stubs from linked hooks where test logic needs to inspect arguments.

### `sources/virtualization-containers/libvirt/tests/virhostcpumock.c`
- Purpose: Mock `virHostCPUGetThreadsPerSubcore()` for controlled POWER SMT behavior.
- Important symbols/config: returns `8` for PPC64, else `0`.
- Dependencies: `virhostcpu.h`, `ARCH_IS_PPC64`.
- Integration role: Stabilizes subcore-related CPU topology tests.
- Risks: Simplifies hardware reality; only emulates one SMT width.
- Study notes: Used implicitly by `virhostcputest` subcore cases.

### `sources/virtualization-containers/libvirt/tests/virhostcputest.c`
- Purpose: Linux-focused host CPU parsing and stats suite: cpuinfo topology extraction, CPU signature, `/proc/stat` stats parsing, CPU map generation.
- Important symbols/config: `virHostCPUGetInfoPopulateLinux`, `virHostCPUReadSignature`, `virHostCPUGetStatsLinux`, `virHostCPUGetMap`; wrapper prefix `"/sys/devices/system"`.
- Dependencies: `virhostcpupriv.h`, `virfilewrapper`, many fixtures under `virhostcpudata`, preload mock `"virhostcpu"`.
- Integration role: Protects node capability reporting correctness used by scheduling and APIs.
- Risks: Large fixture matrix; sensitive to parser assumptions and kernel-format changes.
- Study notes: Test loops over fixture directories for `virHostCPUGetMap`, giving broad regression coverage with little code.

### `sources/virtualization-containers/libvirt/tests/virhostdevtest.c`
- Purpose: Tests hostdev manager state transitions for PCI/NVMe devices: detach/attach, managed vs unmanaged flows, conflict handling, active/inactive bookkeeping.
- Important symbols/config: global `virHostdevManager *mgr`, macros `CHECK_*_LIST_COUNT`, roundtrip scenario tests, NVMe disk XML fixtures.
- Dependencies: `virhostdev.h`, PCI/NVMe/domain disk definitions, preload mock `"virpci"`.
- Integration role: Verifies critical host-device assignment lifecycle used by hypervisor drivers.
- Risks: Stateful global test fixture; ordering assumptions can hide coupling unless reset carefully.
- Study notes: `testNVMeDiskRoundtrip` explicitly resets state first, indicating prior flakiness risk in cross-test contamination.

### `sources/virtualization-containers/libvirt/tests/virhostidmock.c`
- Purpose: Deterministic host identity mocks (hostname + UUID derivation).
- Important symbols/config: `virGetHostname()` => `"hostname"`; `virGetHostUUID()` parses fixed UUID.
- Dependencies: `virutil.h`, `viruuid.h`.
- Integration role: Stabilizes tests depending on host identity.
- Risks: Any logic expecting real host entropy is not exercised.
- Study notes: UUID comment documents generation method (SHA1 DNS namespace).

### `sources/virtualization-containers/libvirt/tests/viridentitytest.c`
- Purpose: Tests identity object attribute immutability and system identity retrieval, including SELinux context handling.
- Important symbols/config: `virIdentitySet/Get*`, mocked `virIdentityEnsureSystemToken`, env toggles `FAKE_SELINUX_CONTEXT`/`FAKE_SELINUX_DISABLED`, optional preload `libsecurityselinuxhelper.so`.
- Dependencies: `viridentitypriv.h`, optional SELinux library.
- Integration role: Guards auth/audit identity metadata behavior.
- Risks: Behavior diverges by build (`WITH_SELINUX`); some scenarios skip.
- Study notes: Confirms attributes are set-once (second set must fail).

### `sources/virtualization-containers/libvirt/tests/viriscsitest.c`
- Purpose: Tests iSCSI helper logic for session discovery, target scanning, and login command orchestration.
- Important symbols/config: command dry-run callback `testIscsiadmCb` emulates multiple `iscsiadm` command outputs including non-flash session format and iface flow.
- Dependencies: `vircommandpriv.h`, `viriscsi.h`; non-Windows only.
- Integration role: Verifies parsing and command composition without real iSCSI daemon/network.
- Risks: Highly coupled to exact command argument ordering and fixture output formats.
- Study notes: Includes both default and initiator-IQN-specific login paths (iface creation/update included).

### `sources/virtualization-containers/libvirt/tests/virjsontest.c`
- Purpose: Broad JSON utility testbed: parsing, formatting, add/remove keys, typed lookup, deep copy, deflattening dotted keys, nested-JSON escaping.
- Important symbols/config: `virJSONValueFromString/ToString`, `virJSONValueObject*` APIs, `virJSONValueObjectDeflatten`, many positive/negative parser cases.
- Dependencies: `virjson.h`, fixtures in `virjsondata`.
- Integration role: Core correctness gate for JSON handling used in QMP/monitor and internal metadata.
- Risks: Strict parser expectations (UTF-8 validity, no comments, no trailing garbage) can break callers if assumptions differ.
- Study notes: Deflatten tests are especially valuable for translating flat keyspaces into nested objects.

### `sources/virtualization-containers/libvirt/tests/virkeycodetest.c`
- Purpose: Tests keyboard scancode/keycode translation across sets and name-to-code lookup.
- Important symbols/config: `virKeycodeValueTranslate`, `virKeycodeValueFromString`, coverage across LINUX/USB/QNUM/ATSET/OSX/WIN32.
- Dependencies: `virkeycode.h`.
- Integration role: Protects input event translation logic for remote console/hypervisor integration.
- Risks: Mapping table changes need synchronized expected values; out-of-range behavior (`-1`) is asserted.
- Study notes: Includes cross-set translations and invalid symbol checks (`KEY_WIBBLE`).

### `sources/virtualization-containers/libvirt/tests/virkmodtest.c`
- Purpose: Validates kernel-module helper command generation for load/unload.
- Important symbols/config: `virKModLoad/Unload`, expected dry-run commands `modprobe -b vfio-pci` and `rmmod vfio-pci`.
- Dependencies: Linux-only, `vircommandpriv.h`, `virkmod.h`.
- Integration role: Smoke test that libvirt issues expected module-management commands.
- Risks: Only command emission is tested, not kernel/module state behavior.
- Study notes: Good low-cost regression guard for CLI syntax changes.

### `sources/virtualization-containers/libvirt/tests/virlockspacetest.c`
- Purpose: Tests lockspace directory/resource lifecycle and locking semantics (exclusive/shared/autocreate/path mode).
- Important symbols/config: `virLockSpaceNew`, `Create/DeleteResource`, `Acquire/ReleaseResource`, flags `VIR_LOCK_SPACE_ACQUIRE_*`.
- Dependencies: `virlockspace.h`, filesystem operations, non-Windows signal handling.
- Integration role: Verifies lock manager behavior used by storage/lease coordination.
- Risks: Relies on local FS behavior and cleanup; stale lock files can interfere if cleanup skipped.
- Study notes: Shared lock test intentionally acquires twice and validates delete refusal until all holders release.

### `sources/virtualization-containers/libvirt/tests/virlogtest.c`
- Purpose: Tests log-line detection and parser logic for log outputs/filters configuration strings.
- Important symbols/config: `virLogProbablyLogMessage`, `virLogParseOutputs`, `virLogParseFilters`.
- Dependencies: `virlog.h`, global error state for expected-failure paths.
- Integration role: Guards logging configuration parsing used by daemon/runtime initialization.
- Risks: Parser strictness (levels/output format) can reject historically tolerated configs.
- Study notes: Negative tests are central here (`foo:stderr`, `5:foo`, `1:+`, etc.).

### `sources/virtualization-containers/libvirt/tests/virmacmaptest.c`
- Purpose: Tests MAC map JSON load/lookup/remove/dump behavior for domain-to-MAC associations.
- Important symbols/config: `virMacMapNew`, `virMacMapLookup/Add/Remove`, `virMacMapDumpStr`, prettify helper.
- Dependencies: `virmacmap.h`, fixtures in `virmacmaptestdata`.
- Integration role: Ensures stable network identity bookkeeping used by virtual network stack components.
- Risks: Uses GSList order-insensitive presence checks; ordering semantics are not validated.
- Study notes: Flush tests build maps programmatically then compare canonical JSON output files.

### `sources/virtualization-containers/libvirt/tests/virmigtest.c`
- Purpose: Tests URI locality check logic for migration preconditions.
- Important symbols/config: `virDomainMigrateCheckNotLocal`, cases for local (`qemu:///system`, localhost) and non-local URIs.
- Dependencies: `libvirt_internal.h`.
- Integration role: Protects safety check preventing invalid local-to-local migration use.
- Risks: URI parsing/policy changes may require revisiting expected pass/fail matrix.
- Study notes: Explicitly resets last error on expected failures.

### `sources/virtualization-containers/libvirt/tests/virmock.h`
- Purpose: Core macro framework for test-time symbol interposition, stubbing, and wrapper delegation.
- Important symbols/config: argument-count/type extraction macros; `VIR_MOCK_LINK_*`, `VIR_MOCK_STUB_*`, `VIR_MOCK_WRAP_*`, `VIR_MOCK_REAL_INIT*`.
- Dependencies: `dlsym`/`RTLD_NEXT`, `internal.h`, optional `__open_2` declaration.
- Integration role: Foundation for nearly all LD_PRELOAD-style mocks in this test tree.
- Risks: Heavy macro complexity; misuse yields hard-to-debug ABI/signature mismatches.
- Study notes: Distinguish “link to wrap_ symbol” vs “pure stub” patterns before adding new mocks.

### `sources/virtualization-containers/libvirt/tests/virmockstathelpers.c`
- Purpose: Portable helper layer to correctly interpose all relevant `stat/lstat` symbol variants across libc/platform combinations.
- Important symbols/config: compile-time selection of `MOCK_STAT*`/`MOCK_LSTAT*`; `virMockStatInit`; redirect hook contract `virMockStatRedirect`.
- Dependencies: `virmock.h`, libc ABI details (`__xstat`, time64, macOS inode64 aliases).
- Integration role: Shared include used by wrappers (e.g., `virfilewrapper.c`) to ensure stat redirection actually intercepts the symbol libvirt calls.
- Risks: Platform ABI drift can silently break interception; fallback defines may hide incomplete coverage.
- Study notes: Read the top comment carefully; it documents the key portability hazards and why this file is included (not linked) into wrappers.

