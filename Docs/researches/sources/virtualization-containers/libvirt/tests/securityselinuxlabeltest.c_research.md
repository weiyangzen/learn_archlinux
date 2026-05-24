# Research: sources/virtualization-containers/libvirt/tests/securityselinuxlabeltest.c

Source group: `group-029674-c67435aca3b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemunbdkittest.c`
- **Purpose:** Validates `qemu_nbdkit` command generation for disk/backing-chain sources against golden `.args` and `.pipe.*` fixtures.
- **Important symbols/config:** `TestInfo`, `testNbdkit()`, `DO_TEST*` macros, mocked `virPipeQuiet()` (stable FD allocation from `777`), mocked `virSecretGetSecretString()`.
- **Dependencies:** QEMU domain parsing, `qemuNbdkitInitStorageSource`, `qemuNbdkitProcessBuildCommand`, `virCommand` dry-run and send-buffer introspection.
- **Integration role:** Focused unit/integration test for nbdkit-backed storage source setup used by QEMU driver command building.
- **Risks/study notes:** FD determinism is critical for fixture stability; secret behavior is synthetic (`<usage>-<id>-secret`), so auth-path semantics are only partially realistic.

### `sources/virtualization-containers/libvirt/tests/qemusecuritymock.c`
- **Purpose:** In-memory syscall/XATTR/SELinux mock layer for `qemusecuritytest`, avoiding root privileges and real filesystem mutation.
- **Important symbols/config:** `ENVVAR`-gated behavior, global hash tables (`xattr_paths`, `chown_paths`, `selinux_paths`), `checkPaths()` integrity verifier, mocked `chown/open/close/stat/xattr` and SELinux hooks.
- **Dependencies:** `virmock`, `virhash`, `virthread`, optional SELinux APIs, `virmockstathelpers.c`.
- **Integration role:** Provides deterministic fake OS/security side effects so label set/restore behavior can be asserted.
- **Risks/study notes:** Global mutable state + env-toggle can leak across tests if cleanup fails; UID/GID packing assumes 16-bit halves; includes platform/compiler workaround (`virFileGetXAttr` quirk on FreeBSD/Clang).

### `sources/virtualization-containers/libvirt/tests/qemusecuritytest.c`
- **Purpose:** End-to-end test of QEMU security labeling + restoration across many domain XML shapes.
- **Important symbols/config:** `prepareObjects()`, `testDomain()`, `ENVVAR` enable/disable, `checkPaths(notRestored)`, security manager stack (DAC + optional SELinux).
- **Dependencies:** `qemu_security`, domain XML parser, capabilities cache helpers, `qemusecuritymock` exported helpers.
- **Integration role:** Verifies `qemuSecuritySetAllLabel` / `qemuSecurityRestoreAllLabel` do not leave ownership/labels/xattrs behind except explicitly exempted paths.
- **Risks/study notes:** Correct `notRestored` derivation is central; false positives likely if disk/backing classification rules change.

### `sources/virtualization-containers/libvirt/tests/qemusecuritytest.h`
- **Purpose:** Shared contract between security test and mock implementation.
- **Important symbols/config:** `ENVVAR "LIBVIRT_QEMU_SECURITY_TEST"`, `checkPaths()`, `freePaths()`.
- **Dependencies:** `internal.h` / GLib hash table type exposure.
- **Integration role:** Ensures both test runner and mock use one toggle name and cleanup API.
- **Risks/study notes:** Small header, but ENVVAR mismatch would silently disable mocking logic.

### `sources/virtualization-containers/libvirt/tests/qemuvhostusertest.c`
- **Purpose:** Tests vhost-user JSON parse/format roundtrip and config path precedence resolution.
- **Important symbols/config:** `testParseFormatVU()`, `testVUPrecedence()`, `virFileWrapperAddPrefix()` mappings, `qemuVhostUserFetchConfigs`.
- **Dependencies:** `qemu_vhost_user`, JSON utilities, file wrapper redirection, `PREFIX`/`SYSCONFDIR`.
- **Integration role:** Guards user/system config discovery ordering and canonicalized serialization of vhost-user metadata.
- **Risks/study notes:** Test strips unparsed JSON keys (`description`, `tags`), so parser coverage is intentionally partial.

### `sources/virtualization-containers/libvirt/tests/qemuxml2argvmock.c`
- **Purpose:** Mock backend for `qemuxml2argv` tests to stabilize host/system-dependent behavior.
- **Important symbols/config:** Fixed-time/page-size helpers, network/tap/hostdev/vhost/tpm/vDPA FD stubs, selective passthrough in `virCommandPassFD()`, path canonicalization exceptions.
- **Dependencies:** QEMU command path internals, virnetdev APIs, virmock symbol interception.
- **Integration role:** Makes command-line generation reproducible regardless host kernel/devices/time.
- **Risks/study notes:** Hardcoded FD numbers and device names are coupled to fixture expectations; accidental FD collisions abort.

### `sources/virtualization-containers/libvirt/tests/qemuxmlactivetest.c`
- **Purpose:** Validates active/status XML parse+format roundtrips and active→inactive formatting behavior.
- **Important symbols/config:** `testCompareStatusXMLToXMLFiles()`, `testqemuActiveXML2XMLCommon*()`, `testRunActive()`, `testRunStatus()`.
- **Dependencies:** `testutilsqemu` capability initialization, domain parse/format flags for status/actual-net/pci state.
- **Integration role:** Ensures runtime state XML remains stable and ABI-safe across formatter/parser passes.
- **Risks/study notes:** `def->id` is force-set to mark active XML; missing this would silently shift formatter mode.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconftest.c`
- **Purpose:** Core mega-harness for QEMU domain XML parse/format/argv/error behavior across capability matrices.
- **Important symbols/config:** `testQemuConfXMLCommon()`, `testCompareXMLToArgv()`, schema validation via `testCompareXMLToArgvValidateSchema*`, massive `DO_TEST_*` macro matrix, duplicate test detection.
- **Dependencies:** QEMU caps caches, qapi schema validator, numerous qemu subsystems (`migration`, `passt`, `slirp`, `virtiofs`, `vhost-user`), file wrapper path virtualization.
- **Integration role:** Regression firewall for nearly all QEMU XML semantics and CLI synthesis.
- **Risks/study notes:** Highly stateful (`driver.config`, env vars, host arch/cpu overrides); ordering/cleanup mistakes can cascade; fixture churn expected when QEMU caps/CPU models evolve.

### `sources/virtualization-containers/libvirt/tests/scsihosttest.c`
- **Purpose:** Linux-only test for SCSI host sysfs helpers.
- **Important symbols/config:** Fake sysfs builder (`create_scsihost`, `init_scsihost_sysfs`), `virSCSIHostGetUniqueId`, `virSCSIHostFindByPCI`.
- **Dependencies:** `virscsihost`, file/symlink ops, `LIBVIRT_FAKE_ROOT_DIR`.
- **Integration role:** Verifies sysfs traversal logic for mapping PCI addresses and SCSI unique IDs.
- **Risks/study notes:** Relies on exact synthetic directory layout/symlink semantics; non-Linux path is skipped.

### `sources/virtualization-containers/libvirt/tests/seclabeltest.c`
- **Purpose:** Smoke test for security manager instantiation and secmodel metadata retrieval.
- **Important symbols/config:** `virSecurityManagerNew(NULL, "QEMU", ...)`, `virSecurityManagerGetModel`, `virSecurityManagerGetDOI`.
- **Dependencies:** `security_driver` API only.
- **Integration role:** Basic sanity gate for secdriver setup in test environment.
- **Risks/study notes:** Minimal coverage; confirms existence, not policy correctness.

### `sources/virtualization-containers/libvirt/tests/secretxml2xmltest.c`
- **Purpose:** Roundtrip tests for secret XML parser/formatter.
- **Important symbols/config:** `virSecretDefParse`, `virSecretDefFormat`, `DO_TEST` list for usage types.
- **Dependencies:** `secret_conf`, fixture dirs `secretxml2xmlin` and `secretxml2xmlin/out`.
- **Integration role:** Protects canonical secret XML serialization and parsing compatibility.
- **Risks/study notes:** `different` field exists but current macro always uses same in/out family (`false`).

### `sources/virtualization-containers/libvirt/tests/securityselinuxhelper.c`
- **Purpose:** LD_PRELOAD SELinux behavior shim for tests; fakes process/file labeling and NFS behavior safely.
- **Important symbols/config:** Overrides `getcon/getpidcon`, `setfilecon/getfilecon`, `statfs`, `security_get_boolean_active`, `selabel_*`; env controls `FAKE_SELINUX_CONTEXT`, `FAKE_SELINUX_DISABLED`.
- **Dependencies:** Real SELinux/libc symbols via `virmock`, xattr operations, Linux `statfs` magic.
- **Integration role:** Enables deterministic SELinux tests without requiring real policy/context mutation privileges.
- **Risks/study notes:** Interposes low-level symbols globally; path-based special-case (`.../nfs/`) is brittle but intentional.

### `sources/virtualization-containers/libvirt/tests/securityselinuxlabeltest.c`
- **Purpose:** Tests SELinux labeling of domain resources (disks/kernel/chardev/NFS) against expected contexts.
- **Important symbols/config:** `testSELinuxLoadFileList`, `testSELinuxLoadDef`, `virSecurityManagerSetAllLabel`, `testSELinuxCheckLabels`, `FAKE_SELINUX_CONTEXT`.
- **Dependencies:** SELinux APIs + helper preload library, QEMU driver init/caps insertion, filesystem/xattr support check.
- **Integration role:** Validates applied labels on real files and expected EOPNOTSUPP behavior for NFS-like paths.
- **Risks/study notes:** Requires working user xattrs; test mutates build-tree files and must clean robustly.

### `sources/virtualization-containers/libvirt/tests/securityselinuxtest.c`
- **Purpose:** Validates SELinux dynamic label generation ranges/user-role-type composition from process context.
- **Important symbols/config:** `testBuildDomainDef`, `testSELinuxGenLabel`, `testSELinuxCheckCon`, multiple `DO_TEST_GEN_LABEL` permutations.
- **Dependencies:** SELinux context parsing library, security manager `selinux` driver, helper preload for fake contexts.
- **Integration role:** Ensures generated domain/image labels follow expected role/type and MLS/MCS constraints.
- **Risks/study notes:** Range parser assertions are strict and string-format sensitive; designed around SELinux context textual conventions.

### `sources/virtualization-containers/libvirt/tests/shunloadhelper.c`
- **Purpose:** Shared-library helper that initializes libvirt and seeds thread-local error state.
- **Important symbols/config:** `shunloadStart()`, custom `virSetErrorFunc`, deliberate failing API call (`virDomainDestroy(NULL)`).
- **Dependencies:** libvirt public API; built into `libshunload.so`.
- **Integration role:** Companion piece for unload/`dlclose` safety regression test.
- **Risks/study notes:** Intentionally creates TLS cleanup work to trigger unload edge case.

### `sources/virtualization-containers/libvirt/tests/shunloadtest.c`
- **Purpose:** Reproduces historical crash risk when `libvirt.so` is `dlclose`’d before worker thread exit.
- **Important symbols/config:** `dlopen/dlsym/dlclose`, thread sync (`pthread_cond/mutex`), SIGSEGV handler emitting `FAIL`.
- **Dependencies:** Linux `dl*`/pthread/signal runtime; helper library entry `shunloadStart`.
- **Integration role:** Verifies `-z nodelete` style mitigation by asserting thread exits without segfault after unload.
- **Risks/study notes:** Race-sensitive by nature; intentionally avoids linking test binary against libvirt directly.

### `sources/virtualization-containers/libvirt/tests/sockettest.c`
- **Purpose:** Exhaustive unit tests for socket address parsing/formatting/network math utilities.
- **Important symbols/config:** Tests for parse/format, ranges, netmask checks, prefix masking, wildcard detection, numeric-family/localhost/subnet-prefix conversion.
- **Dependencies:** `virsocketaddr` utility APIs and `virTestRun` harness.
- **Integration role:** Regression coverage for networking helpers used broadly across drivers and config validators.
- **Risks/study notes:** Includes platform-specific expectation guard (octal IPv4 localhost skipped on macOS).

### `sources/virtualization-containers/libvirt/tests/ssh.c`
- **Purpose:** Tiny fake `ssh` executable used by higher-level tests.
- **Important symbols/config:** Argument-triggered modes: `nosuchhost` (connect fail), `crashinghost` (partial stdout + error), default echo behavior.
- **Dependencies:** Standard I/O only; non-Windows execution path.
- **Integration role:** Deterministic subprocess behavior injector for remote transport/error-path tests.
- **Risks/study notes:** Behavior is intentionally simplistic; not a protocol emulator.

### `sources/virtualization-containers/libvirt/tests/storagepoolcapstest.c`
- **Purpose:** Validates formatting of storage pool capability XML for different driver capability sets.
- **Important symbols/config:** `test_virCapabilitiesAddFullStoragePool`, `test_virCapabilitiesAddFSStoragePool`, `virStoragePoolCapsNew/Format`.
- **Dependencies:** `virCaps`, `storage_conf`, `storage_capabilities`.
- **Integration role:** Ensures advertised pool capability documents match fixtures for full vs fs-only support.
- **Risks/study notes:** Coverage is format-level; does not exercise runtime pool probing logic.

