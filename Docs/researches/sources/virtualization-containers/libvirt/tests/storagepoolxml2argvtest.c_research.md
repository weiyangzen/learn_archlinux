# Research: sources/virtualization-containers/libvirt/tests/storagepoolxml2argvtest.c

Source group: `group-029675-b317209b1e84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [storagepoolxml2argvtest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/storagepoolxml2argvtest.c)
- **Purpose:** Validates storage pool XML parsing plus backend command construction (`xml -> argv`) against golden `.argv` files.
- **Key symbols/config:** `testCompareXMLToArgvFiles`, `testCompareXMLToArgvHelper`, `DO_TEST/DO_TEST_FAIL/DO_TEST_PLATFORM`; platform suffix selection via `__linux__`/`__FreeBSD__`; gated case `#if WITH_STORAGE_FS`.
- **Dependencies:** `virStoragePoolDefParse`, `virStorageBackendFileSystemMountCmd`, `virStorageBackendLogicalChangeCmd`, `virCommandToStringFull`, `virTestCompareToFileFull`, `storageRegisterAll`.
- **Integration role:** Regression coverage for pool backend command generation (mount/vgchange) from XML fixtures.
- **Risks:** `shouldFail` path forces success in cleanup, so negative tests mainly assert “failed somewhere,” not exact failure reason; many pool types intentionally untested for argv mapping.
- **Study notes:** Focus on FS/NETFS/LOGICAL branches; check fixture dirs `storagepoolxml2xmlin/` and `storagepoolxml2argvdata/`.

### [storagepoolxml2xmltest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/storagepoolxml2xmltest.c)
- **Purpose:** Round-trip storage pool XML parser/formatter stability test (`in -> parse -> format -> out`).
- **Key symbols/config:** `testCompareXMLToXMLFiles`, `DO_TEST`; `#ifdef WITH_STORAGE_FS`, `#ifdef WITH_STORAGE_RBD` conditionally add cases.
- **Dependencies:** `virStoragePoolDefParse`, `virStoragePoolDefFormat`, `virTestCompareToFile`, `storageRegisterAll`.
- **Integration role:** Guards canonical formatting and compatibility across many pool types.
- **Risks:** Only checks deterministic text output; semantic equivalence beyond formatter output is indirect.
- **Study notes:** Compare `storagepoolxml2xmlin` vs `storagepoolxml2xmlout` fixture pairs for expected normalization rules.

### [storagevolxml2argvtest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/storagevolxml2argvtest.c)
- **Purpose:** Verifies `qemu-img` command lines produced from storage volume XML, including conversion and encryption multi-step flows.
- **Key symbols/config:** `testSetVolumeType`, `testCompareXMLToArgvFiles`; `create_tool="qemu-img"`; parse flags (`VIR_VOL_XML_PARSE_NO_CAPACITY`, `VIR_VOL_XML_PARSE_OPT_CAPACITY`); create flags (`VIR_STORAGE_VOL_CREATE_PREALLOC_METADATA`).
- **Dependencies:** `virStorageVolDefParse`, `virStorageBackendCreateQemuImgCmdFromVol`, `virCommandToString`, storage pool object APIs.
- **Integration role:** High-value coverage of complex image creation/conversion command synthesis (raw/qcow2/luks combinations).
- **Risks:** Reimplements part of backend flow in test harness (convert-step loop), so drift is possible if backend logic changes.
- **Study notes:** Negative tests (`DO_TEST_FAIL`) and encryption convert sequences are the most behavior-rich paths.

### [storagevolxml2xmltest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/storagevolxml2xmltest.c)
- **Purpose:** Round-trip parser/formatter tests for volume XML with pool context.
- **Key symbols/config:** `testCompareXMLToXMLFiles(poolxml,inxml,outxml,flags)`, `DO_TEST_FULL`; no-capacity parsing case for `vol-qcow2-nocapacity`.
- **Dependencies:** `virStoragePoolDefParse`, `virStorageVolDefParse`, `virStorageVolDefFormat`, `virTestCompareToFile`.
- **Integration role:** Ensures output canonicalization for file/block/gluster/logical volume schemas.
- **Risks:** Coverage depends on fixture breadth; no runtime backend interaction.
- **Study notes:** Pool XML context materially affects parsing/formatting behavior; keep that in mind when reading failures.

### [sysinfotest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/sysinfotest.c)
- **Purpose:** Tests architecture-specific sysinfo collection and XML formatting.
- **Key symbols/config:** `testDMIDecodeDryRun` intercepts command execution; `virCommandSetDryRun`; `TEST(name, func)` maps dataset prefix to reader (`virSysinfoReadDMI/ARM/PPC/S390`).
- **Dependencies:** `virSysinfoSetup`, `virSysinfoFormat`, `virFileReadAll`, `virCommandDryRunToken`.
- **Integration role:** Decouples sysinfo parsing from host hardware by replaying fixture data.
- **Risks:** Dry-run emulation must stay aligned with actual `dmidecode` calling conventions.
- **Study notes:** OEM-string path in dry-run callback is intentionally tricky and worth tracing.

### [testutils.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutils.c)
- **Purpose:** Core test framework runtime for libvirt tests (execution, logging, diffing, environment setup, helpers).
- **Key symbols/config:** `virTestRun`, `virTestMain`, `virTestCompareToFileFull`, `virTestDifference*`, `VIR_TEST_RANGE` bitmap selection, `VIR_TEST_REGENERATE_OUTPUT`, fake root helpers.
- **Dependencies:** GLib, vir* utility stack (`virbitmap`, `virfile`, `virlog`, `virerror`, `virCapabilities`, domain XML parsers).
- **Integration role:** Shared infrastructure used by nearly every test binary in this tree.
- **Risks:** Global mutable state (`testCounter`, bitmaps, env vars) is not thread-safe; regeneration mode can overwrite expected outputs.
- **Study notes:** Understand `virTestMain` lifecycle (preload, path/env setup, fake root, run, summarize failures) before debugging test harness issues.

### [testutils.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutils.h)
- **Purpose:** Public header for test harness APIs/macros.
- **Key symbols/config:** `EXIT_AM_SKIP/EXIT_AM_HARDFAIL`, `VIR_TEST_MAIN`, `VIR_TEST_MAIN_PRELOAD`, `VIR_TEST_PRELOAD`, compare/diff/log APIs, helper init APIs for caps/XML.
- **Dependencies:** Build defines `abs_srcdir`/`abs_builddir` must exist; platform preload variable differences (Linux vs macOS).
- **Integration role:** Standard entry-point contract for test executables.
- **Risks:** `VIR_TEST_PRELOAD` macro may `execv()` process; misuse can cause confusing reruns/reexec loops.
- **Study notes:** Header mirrors most of `testutils.c`; use it to map test file patterns quickly.

### [testutilshostcpus.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilshostcpus.h)
- **Purpose:** Static host CPU fixture definitions and lookup helpers for tests.
- **Key symbols/config:** `cpuDefaultData`, `cpuHaswellData`, `cpuPower*Data`, `testUtilsHostCpusGetDefForModel`, `testUtilsHostCpusGetDefForArch`.
- **Dependencies:** `virCPUDefCopy`, `virArch` predicates/macros.
- **Integration role:** Provides deterministic host CPU models across driver tests.
- **Risks:** Static fixtures can lag real-world models/features; limited model mapping.
- **Study notes:** Returned defs are copies; callers own lifecycle.

### [testutilslxc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilslxc.c)
- **Purpose:** LXC-specific test helper initialization (`WITH_LXC` only).
- **Key symbols/config:** `testLXCCapsInit`, `testLXCDriverInit`, `testLXCDriverFree`.
- **Dependencies:** LXC driver/domain config (`lxcDomainXMLConfInit`), capability APIs, mutex APIs.
- **Integration role:** Builds minimal fake LXC driver context for parser/driver unit tests.
- **Risks:** Only basic capability matrix; not a full runtime emulation.
- **Study notes:** Compile guard means unavailable in non-LXC builds.

### [testutilslxc.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilslxc.h)
- **Purpose:** Declares LXC test helper APIs and fake device path constants.
- **Key symbols/config:** `FAKEDEVDIR0`, `FAKEDEVDIR1`, driver init/free prototypes.
- **Dependencies:** `lxc/lxc_conf.h`.
- **Integration role:** Shared by LXC tests and mocks (notably cgroup mock code).
- **Risks:** Hard-coded fake device paths must match mock assumptions.

### [testutilsqemu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilsqemu.c)
- **Purpose:** Large QEMU test utility layer: fake host/tool discovery, driver bootstrap, caps loading/caching, test argument plumbing, FD-pass helpers.
- **Key symbols/config:** `qemuTestDriverInit/Free`, `qemuTestSetHostArch/CPU`, `testQemuGetLatestCaps`, `testQemuGetRealCaps`, `testQemuInfoSetArgs`, `testQemuPrepareHostBackendChardevOne`.
- **Dependencies:** QEMU internals (`qemu_caps`, `qemu_domain`, `qapi schema loader`), file cache, host CPU fixtures, security manager, event state.
- **Integration role:** Backbone for most QEMU-domain/unit tests, enabling deterministic capabilities and isolated driver state dirs.
- **Risks:** Heavy global/static fixture use (`cpuDefault` etc.) and many environment-driven branches increase coupling; cached borrowed pointers must be handled carefully.
- **Study notes:** Start with `qemuTestDriverInit` + `testQemuInfoInitArgs` to understand end-to-end test context creation.

### [testutilsqemu.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilsqemu.h)
- **Purpose:** QEMU test utility declarations, constants, and shared structs.
- **Key symbols/config:** `TEST_QEMU_CAPS_PATH`, `testQemuInfo`, `testQemuArgs`, `testQemuConf`, arg enums (`ARG_*`), flag enums (`FLAG_*`), GIC constants.
- **Dependencies:** QEMU capability/config headers, file cache, domain config.
- **Integration role:** Contract consumed by many qemu test sources for standardized setup and argument injection.
- **Risks:** Vararg argument protocol (`ARG_* ... ARG_END`) is flexible but error-prone if misordered/mismatched.

### [testutilsqemuschema.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilsqemuschema.c)
- **Purpose:** Validates QMP command/argument JSON objects against QEMU QAPI schema fixtures.
- **Key symbols/config:** Recursive validators for `builtin/object/enum/array/alternate`; `testQEMUSchemaValidateCommand`; feature checks for `deprecated`/`unstable`; variant/tag merging.
- **Dependencies:** `virJSONValue*` APIs, `virQEMUQAPISchemaPathGet/Convert`, buffer debug logging, qemu caps/replies fixture loader.
- **Integration role:** Catches monitor protocol drift versus schema, strengthening monitor interaction tests.
- **Risks:** Complex recursive validation logic; schema format changes (e.g., enum `members` vs `values`) need maintenance.
- **Study notes:** Distinguish return codes: `0` valid, `-1` mismatch, `-2` schema/internal issue.

### [testutilsqemuschema.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilsqemuschema.h)
- **Purpose:** Public interface for QEMU schema validation/load helpers.
- **Key symbols/config:** `testQEMUSchemaValidate`, `testQEMUSchemaValidateCommand`, `testQEMUSchemaEntryMatchTemplate`, `testQEMUSchemaLoad*`.
- **Dependencies:** hash/json/buffer headers.
- **Integration role:** Allows QEMU tests to reuse strict schema checks with consistent semantics.
- **Risks:** Varargs template matcher requires strict caller discipline.

### [testutilsxen.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilsxen.c)
- **Purpose:** Xen/libxl test helper to initialize minimal caps and driver context.
- **Key symbols/config:** `testXLInitCaps`, `testXLInitDriver`, `testXLFreeDriver`; guest machine sets (`xenfv`, `xenpv`, `xenpvh`).
- **Dependencies:** libxl config APIs, capabilities APIs, host CPU fixture.
- **Integration role:** Supports Xen XML/config tests without full libxl runtime.
- **Risks:** Limited machine/capability scope can hide edge cases present in real deployments.
- **Study notes:** `driver->config->logDir` overridden to `abs_builddir` for test isolation.

### [testutilsxen.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/testutilsxen.h)
- **Purpose:** Xen test helper declarations (guarded by `WITH_LIBXL`).
- **Key symbols/config:** `testXLInitDriver`, `testXLFreeDriver`.
- **Dependencies:** `libxl/libxl_conf.h` under compile guard.
- **Integration role:** Shared include for Xen-related test units.
- **Risks:** No-op on builds without libxl support.

### [utiltest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/utiltest.c)
- **Purpose:** Unit tests for general utility helpers (disk naming/parsing, version parsing, rounding, overflow macro, kernel cmdline parsing/matching, subid parsing).
- **Key symbols/config:** extensive test tables (`diskNames`, `versions`, `kEntries`, `kMatchEntries`), `DO_TEST` macro.
- **Dependencies:** `virutil.h` APIs including `virIndexToDiskName`, `virDiskNameParse`, `virKernelCmdline*`, `virGetSubIDs`.
- **Integration role:** Validates low-level utility invariants used by multiple subsystems.
- **Risks:** Large static expectation tables are brittle if parser semantics intentionally change.
- **Study notes:** NVMe parsing and cmdline quoting cases are high-signal regression targets.

### [vboxsnapshotxmltest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vboxsnapshotxmltest.c)
- **Purpose:** VirtualBox snapshot `.vbox` round-trip test with filtering of variable timestamp fields.
- **Key symbols/config:** `testFilterXML` removes regex-matched `lastStateChange=...`; `virVBoxSnapshotConfLoadVboxFile` + save/load compare.
- **Dependencies:** `WITH_VBOX` guard, GLib regex, VBox snapshot conf APIs, testutils file compare.
- **Integration role:** Ensures snapshot config load/save stability while tolerating expected nondeterministic fields.
- **Risks:** Regex-based filtering can miss other nondeterministic attributes if format evolves.
- **Study notes:** Writes temporary output under `abs_builddir/vboxsnapshotxmldata`.

### [viracpitest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/viracpitest.c)
- **Purpose:** Tests ACPI IORT parsing for aarch64 SMMU-related node detection.
- **Key symbols/config:** `testAarch64SMMUData`, `testAarch64SMMU`, expected `nnodes` + expected node-type bitmap comparison.
- **Dependencies:** private ACPI parser (`virAcpiParseIORT`), `virBitmap`, IORT node type enums/stringifier.
- **Integration role:** Protects firmware-table parsing logic used for device/IOMMU topology understanding.
- **Risks:** Assumes fixture tables and parser stay synchronized; node count/type-only checks ignore deeper field validation.
- **Study notes:** `printBitmap` aids human diagnosis for type mismatches.

### [viralloctest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/viralloctest.c)
- **Purpose:** Validates allocation helper macros preserve data and semantics across grow/shrink/insert operations.
- **Key symbols/config:** tests for `VIR_REALLOC_N`, `VIR_EXPAND_N`, `VIR_SHRINK_N`, `VIR_RESIZE_N`, `VIR_INSERT_ELEMENT`.
- **Dependencies:** `viralloc` macro suite, test harness.
- **Integration role:** Guards core memory-management macro correctness used pervasively across libvirt.
- **Risks:** Mostly happy-path; OOM behavior is only lightly inferred.
- **Study notes:** Check pointer-nulling expectations after `VIR_FREE`.

### [virauthconfigtest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virauthconfigtest.c)
- **Purpose:** Tests auth configuration lookup from in-memory `auth.conf` data.
- **Key symbols/config:** `ConfigLookupData`, `testAuthLookup`, `TEST_LOOKUP`; fixture sections `credentials-*` and `auth-libvirt-*`.
- **Dependencies:** `virAuthConfigNewData`, `virAuthConfigLookup`, logging (`VIR_WARN`).
- **Integration role:** Verifies host/service/credential mapping logic used by RPC/auth flows.
- **Risks:** In-memory config may not cover file-IO edge conditions.
- **Study notes:** Includes both positive and negative lookup cases.

### [virbitmaptest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virbitmaptest.c)
- **Purpose:** Comprehensive bitmap API test suite (parse/format/bit ops/set algebra/growth/shrink/string encodings).
- **Key symbols/config:** `test1..test17`, `TESTBINARYOP`, helpers `checkBitmap`, `testBit`.
- **Dependencies:** `virBitmap` APIs (`Parse`, `Format`, `Intersect`, `Subtract`, `Union`, `ParseUnlimited*`, etc.).
- **Integration role:** Ensures correctness of a foundational data structure used widely in CPU/capability handling.
- **Risks:** Dense case matrix; failures can be subtle due to representation conventions (`0,^0` as empty sentinel form).
- **Study notes:** Binary-op sections (`test11/14/15`) are key for set-theory semantics.

### [virbuftest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virbuftest.c)
- **Purpose:** Tests `virBuffer` behavior: indentation, append APIs, escaping, trimming, buffer concatenation, autocleanup.
- **Key symbols/config:** `testBufAutoIndent`, `testBufTrim*`, `testBufEscape*`, `testBufAddBuffer`, `testBufSetIndent`.
- **Dependencies:** `virbuffer` APIs and test compare helpers.
- **Integration role:** Protects text/XML generation utility reliability throughout libvirt codegen/formatting paths.
- **Risks:** Assertions are string-exact; minor formatting rule changes cascade widely.
- **Study notes:** Escape tests clarify XML/shell/regex escaping contracts.

### [vircaps2xmltest.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmltest.c)
- **Purpose:** Tests host capability XML generation from mocked sysfs/resctrl trees.
- **Key symbols/config:** `virCapabilitiesData` (arch + migrate flags), `virFileWrapperAddPrefix` remapping, `VIR_TEST_MAIN_PRELOAD(..., VIR_TEST_MOCK("virnuma"))`.
- **Dependencies:** capabilities subsystem, NUMA host probing, file wrapper mock layer.
- **Integration role:** Regression coverage for capabilities XML across CPU/cache/HMAT/resctrl scenarios.
- **Risks:** Depends on fixture fidelity to kernel/sysfs layouts.
- **Study notes:** Prefix wrapper isolation is central; verify cleanup via `virFileWrapperClearPrefixes()`.

### [vircgroupmock.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircgroupmock.c)
- **Purpose:** Linux-only syscall/mock layer to emulate cgroup v1/v2 filesystems and selected `/proc`/`/sys` behavior for tests.
- **Key symbols/config:** overrides for `fopen/access/mkdir/open/__open_2/stat`; env-driven mode `VIR_CGROUP_MOCK_MODE` (`legacy|hybrid|unified`), input fixture selector `VIR_CGROUP_MOCK_FILENAME`.
- **Dependencies:** `virmock`, fake root env (`LIBVIRT_FAKE_ROOT_DIR`), cgroup device helper, LXC fake device constants.
- **Integration role:** Enables deterministic cgroup tests without touching host cgroup mounts.
- **Risks:** High complexity and syscall interception can diverge from real kernel behavior; global env/state coupling is significant.
- **Study notes:** Trace path rewriting rules (`SYSFS_CGROUP_PREFIX` redirection) first when diagnosing mock-related failures.

