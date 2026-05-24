# Research: sources/virtualization-containers/qemu/tests/qtest/cmsdk-apb-dualtimer-test.c

Source group: `group-036890-1dc9ff200c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qtest/bios-tables-test.c`
- **Purpose:** End-to-end regression suite for ACPI + SMBIOS table generation across many machine types/architectures/options, comparing runtime-generated tables against golden binaries in `tests/data/acpi`.
- **Important symbols/config:** `test_data` (central scenario state), `test_acpi_*` pipeline (`load_tables` → checksum/table extraction → AML/ASL compare), `test_smbios_*` validators, `ACPI_REBUILD_EXPECTED_AML` env gate, `bios-tables-test-allowed-diff.h` allowlist workflow, optional IASL decompilation path.
- **Dependencies:** qtest/QMP APIs, `acpi-utils.h`, `boot-sector.h`, SMBIOS structs, TPM emulator helpers, glib file/process utilities, optional `CONFIG_IASL`.
- **Integration role:** Canonical “golden master” guard for firmware-table ABI; catches unintended AML/SMBIOS drift from machine/device/firmware changes and validates many feature combinations (hotplug, NUMA/HMAT, IOMMU, CXL, TPM, UEFI virt boards, etc.).
- **Risks:** High brittleness (binary fixtures + ordering assumptions), heavy environment coupling (firmware blobs, IASL, accel availability), large matrix runtime cost, and noisy maintenance when legitimate ACPI changes happen. In the provided excerpt, a few string concatenations look malformed (likely transcription artifacts, but worth verifying in-tree).
- **Study notes:** Start from `process_acpi_tables_noexit()`, then `test_acpi_asl()`/`test_smbios_structs()`, then `main()` registration matrix. The comment block at top documents the expected patch workflow for ACPI table updates.

### `sources/virtualization-containers/qemu/tests/qtest/boot-order-test.c`
- **Purpose:** Verifies boot-order semantics and reset behavior across PC CMOS and fw_cfg-based machines.
- **Important symbols/config:** `boot_order_test` table vectors (`expected_boot`, `expected_reboot`), `test_a_boot_order()`, readers `read_boot_order_pc()` and fw_cfg readers for pmac/sun.
- **Dependencies:** qtest init/reset, RTC IO port access on PC, `libqos/fw_cfg`.
- **Integration role:** Guards command-line `-boot` behavior contract, especially `once=` vs persistent order on reset.
- **Risks:** Machine/address-specific assumptions (CMOS registers, fw_cfg MMIO/IO addresses) can break with platform refactors.
- **Study notes:** Compare `test_cases_pc` vs `test_cases_fw_cfg` to see intended semantic differences.

### `sources/virtualization-containers/qemu/tests/qtest/boot-sector.c`
- **Purpose:** Shared helper to create minimal boot media payloads and detect firmware reached “booted enough” state via memory signature.
- **Important symbols/config:** `SIGNATURE`/`SIGNATURE_ADDR`, arch-specific payload blobs (`x86_boot_sector`, `s390x_*`, PPC OpenFirmware script), `boot_sector_init()`, `boot_sector_test()`, `boot_sector_cleanup()`.
- **Dependencies:** qtest memory IO/QMP status polling, temp file APIs.
- **Integration role:** Synchronization primitive for many boot-related tests (wait until firmware/kernel path executed).
- **Risks:** Polling/timeouts can be flaky on slow CI; arch support is explicit and assertive (`g_assert_not_reached()` for unknown arch).
- **Study notes:** `boot_sector_test()` both checks signature and confirms VM stays `running` during wait.

### `sources/virtualization-containers/qemu/tests/qtest/boot-sector.h`
- **Purpose:** Public interface for boot-sector helper utilities.
- **Important symbols/config:** Decls for `boot_sector_init/test/cleanup`.
- **Dependencies:** `libqtest.h`.
- **Integration role:** Shared utility header used by ACPI/CDROM and related boot tests.
- **Risks:** Minimal; contract depends on caller supplying `mkstemp`-style mutable template.
- **Study notes:** Keep function semantics aligned with implementation in `boot-sector.c`.

### `sources/virtualization-containers/qemu/tests/qtest/boot-serial-test.c`
- **Purpose:** Smoke tests that firmware or tiny injected kernels emit expected serial strings on many machine/arch combos.
- **Important symbols/config:** `testdef_t` matrix (`arch`, `machine`, `extra`, `expect`, optional `kernel`/`bios` blobs), `check_guest_output()`, `test_machine()`.
- **Dependencies:** qtest process control, temp files, serial chardev file backend, arch-specific binary snippets.
- **Integration role:** Broad “does it boot far enough to print?” sanity coverage without full guest OS.
- **Risks:** Timing-sensitive polling, output-string fragility when firmware banners change, long matrix runtime.
- **Study notes:** The `tests[]` table is the primary coverage spec; each entry documents intended firmware identity.

### `sources/virtualization-containers/qemu/tests/qtest/cdrom-test.c`
- **Purpose:** Validates CD-ROM parameter plumbing and bootability in selected configurations.
- **Important symbols/config:** ISO builder (`prepare_image()` via `xorrisofs`), `test_cdrom_param()` (`info block` path check), `test_cdboot()` using `boot_sector_test()`, per-arch test registration.
- **Dependencies:** external `xorrisofs`, boot-sector helper, qtest accel availability.
- **Integration role:** Cross-checks block-device wiring and boot selection for CD media across buses/controllers.
- **Risks:** External tool dependency and feature probing can cause skip-heavy or environment-specific behavior.
- **Study notes:** Distinguish lightweight param tests from actual boot tests (x86/s390x).

### `sources/virtualization-containers/qemu/tests/qtest/cmsdk-apb-dualtimer-test.c`
- **Purpose:** Functional test of CMSDK APB dualtimer behavior on `mps2-an385`.
- **Important symbols/config:** register offsets for timer1/2, control bits (`CTRL_*`), `clock_step()`-driven timing assertions.
- **Dependencies:** `libqtest-single` MMIO helpers and deterministic virtual clock stepping.
- **Integration role:** Device-model correctness checks for countdown, interrupt, wrap/periodic, and prescaler behavior.
- **Risks:** Assumes board clock rate (25MHz); board/device clock model changes require expected timing updates.
- **Study notes:** `test_dualtimer()` and `test_prescale()` intentionally cover distinct mode semantics.

### `sources/virtualization-containers/qemu/tests/qtest/cmsdk-apb-timer-test.c`
- **Purpose:** Validates single CMSDK APB timer reload/interrupt semantics.
- **Important symbols/config:** `CTRL/VALUE/RELOAD/INTSTATUS` offsets, W1C check on `INTSTATUS`.
- **Dependencies:** `libqtest-single`, deterministic `clock_step()`.
- **Integration role:** Baseline regression guard for timer countdown/reload and interrupt clear behavior.
- **Risks:** Same clock-rate coupling as dualtimer tests.
- **Study notes:** Uses simple control value `9`; inspect device docs/model for bit mapping when extending.

### `sources/virtualization-containers/qemu/tests/qtest/cmsdk-apb-watchdog-test.c`
- **Purpose:** Verifies watchdog behavior across Luminary (`lm3s811evb`) and MPS2 variants, including reset semantics and board-specific quirks.
- **Important symbols/config:** `CMSDKAPBWatchdogTestArgs` machine table (`tick`, base addr), `system_reset()` helper, tests for countdown, clock-change, reset defaults, INTEN gating, Luminary “INTEN ignore after enable”.
- **Dependencies:** qtest single-mode MMIO/QMP, bitfield helpers (`extract32/deposit32`) for RCC clock divider manipulation.
- **Integration role:** Encodes spec + board-quirk compatibility contracts for watchdog model.
- **Risks:** Mixed board-specific assumptions increase maintenance complexity; relies on precise timing and reset event behavior.
- **Study notes:** `test_clock_change()` is explicitly Stellaris-only and validates dynamic clock coupling.

### `sources/virtualization-containers/qemu/tests/qtest/cpu-plug-test.c`
- **Purpose:** Exercises CPU hotplug using `query-hotpluggable-cpus` + `device_add` on supported machine families.
- **Important symbols/config:** `PlugTestData`, `test_plug_with_device_add()`, per-arch case builders (`add_pc_*`, `add_pseries_*`, etc.).
- **Dependencies:** QMP list parsing (`QDict/QList`), machine enumeration helpers.
- **Integration role:** Validates hotpluggable CPU topology exposure and device model names by architecture.
- **Risks:** Device-model naming/version gating is fragile (machine version prefixes, CPU model availability).
- **Study notes:** Hotplugs every candidate lacking `qom-path`; good starting point for diagnosing topology regressions.

### `sources/virtualization-containers/qemu/tests/qtest/cxl-test.c`
- **Purpose:** Smoke coverage for CXL topology construction and type3 device configurations.
- **Important symbols/config:** command-line macro templates (`QEMU_PXB_CMD`, `QEMU_*RP`, `QEMU_*T3D`), per-scenario qtest start/stop functions.
- **Dependencies:** qtest single-run launcher, POSIX temp dirs for file-backed memory/LSA.
- **Integration role:** Validates that representative CXL topologies instantiate successfully on x86 and selected aarch64 virt case.
- **Risks:** Primarily “start-up only” validation (little behavioral assertion), so semantic bugs can pass if config still parses.
- **Study notes:** Useful as topology recipe catalog; extend with QMP/ACPI assertions for deeper confidence.

### `sources/virtualization-containers/qemu/tests/qtest/dbus-display-test.c`
- **Purpose:** Tests D-Bus display interface plumbing (VM metadata, console listener registration, optional shared-memory map path, keyboard injection).
- **Important symbols/config:** `test_setup()` P2P dbus wiring, generated proxies/skeletons (`QemuDBusDisplay1*`), async listener registration callbacks, keyboard scan-code assertions via PS/2 ports.
- **Dependencies:** GLib/GIO D-Bus, qtest QMP client socket attach, unix fd passing (`GUnixFDList`) on non-Windows.
- **Integration role:** End-to-end validation that display D-Bus API is usable by external clients and can drive input/events.
- **Risks:** Async/threaded flow is timing-sensitive; platform divergence (WIN32 vs UNIX map path) complicates behavior parity.
- **Study notes:** Focus on `test_dbus_display_console()` for lifecycle orchestration and callback ordering.

### `sources/virtualization-containers/qemu/tests/qtest/dbus-vmstate-test.c`
- **Purpose:** Migration test suite for `dbus-vmstate` object integration across source/destination D-Bus servers.
- **Important symbols/config:** `Test`/`TestServer` structs capturing save/load calls, fake VMState D-Bus methods (`vmstate_save/load`), id-list filtering (`set_id_list()`), migration orchestration with event watching.
- **Dependencies:** qtest migration helpers (`migration-qmp.h`), `GTestDBus`, object-manager server setup, subprocess trap for expected-failure noise suppression.
- **Integration role:** Ensures VMState plugin data transfer semantics (all IDs, subset, missing src/dst failures) during live migration.
- **Risks:** Complex multi-bus/thread/event choreography can be flaky; failure-path checks rely on specific migration event sequencing.
- **Study notes:** Compare `without-list`, `only-a`, `missing-src`, `missing-dst` to understand id-list contract boundaries.

### `sources/virtualization-containers/qemu/tests/qtest/dbus-vnc-test.c`
- **Purpose:** End-to-end tests for standalone `qemu-vnc` D-Bus/VNC bridge: lifecycle, properties, auth modes (none/password/SASL/TLS/authz).
- **Important symbols/config:** `DbusTest` harness, `setup_dbus_test_full()` (bus + QEMU + qemu-vnc subprocess), libvncclient signal handlers, raw VeNCrypt/TLS handshake helper (`try_raw_tls_connect()`), optional SASL/TLS fixture builders.
- **Dependencies:** `QTEST_QEMU_VNC_BINARY`, `GTestDBus`, libgvnc, optional `CONFIG_VNC_SASL`, `CONFIG_TASN1` and GnuTLS helpers.
- **Integration role:** High-level compatibility test between QEMU display D-Bus export and external VNC service/auth stack.
- **Risks:** Explicitly marked flaky (gated by `QEMU_TEST_FLAKY_TESTS`); many external/runtime dependencies; race risk around service readiness and auth state propagation.
- **Study notes:** `server-props` + `client-lifecycle` give core API shape; auth tests are useful but env-sensitive.

### `sources/virtualization-containers/qemu/tests/qtest/device-introspect-test.c`
- **Purpose:** Robustness tests for device introspection interfaces (`device-list-properties`, `device_add help`, `qom-list-types`).
- **Important symbols/config:** QOM type walkers/indexers (`qom_list_types`, `qom_type_index`, `qom_has_parent`), tree stability checks around introspection calls.
- **Dependencies:** QMP/HMP parsing via QObjects, machine enumeration utilities.
- **Integration role:** Guards against crashes, dangling pointers, and inconsistent type metadata during introspection.
- **Risks:** Mostly survivability checks, not deep semantic validation of property correctness.
- **Study notes:** `test_device_intro_concrete()` intentionally probes all concrete device types and verifies qom/qtree snapshots unchanged.

### `sources/virtualization-containers/qemu/tests/qtest/device-plug-test.c`
- **Purpose:** Verifies device unplug request handling paths across PCI/CCW/spapr and reset-mediated unplug processing.
- **Important symbols/config:** `wait_device_deleted_event()`, `process_device_remove()` (device_del + system_reset_nowait), JSON-vs-CLI device definition variants.
- **Dependencies:** qtest/QMP event waiting, arch/machine/device availability checks.
- **Integration role:** Ensures unplug requests eventually produce `DEVICE_DELETED` for supported buses/machines.
- **Risks:** Event ordering assumptions (other devices may emit deletes first), architecture-conditional coverage.
- **Study notes:** Good reference for testing deferred unplug semantics when guest isn’t running.

### `sources/virtualization-containers/qemu/tests/qtest/display-vga-test.c`
- **Purpose:** Minimal smoke tests that VGA-related PCI display devices instantiate cleanly.
- **Important symbols/config:** simple per-device `qtest_initf("-vga none -device ...")`, multihead case with `VGA + secondary-vga`.
- **Dependencies:** qtest device presence checks.
- **Integration role:** Fast regression guard for display device creation path.
- **Risks:** No functional rendering/assertion checks; only startup-level validation.
- **Study notes:** Lightweight canary; pair with richer display tests for behavior coverage.

### `sources/virtualization-containers/qemu/tests/qtest/dm163-test.c`
- **Purpose:** Tests DM163 LED driver model behavior and GPIO wiring on `b-l475e-iot01a`.
- **Important symbols/config:** pin enum (`SIN/DCK/RST_B/...`), IRQ intercept macros, bank shift-register test (`test_dm163_bank` widths 144/192), GPIO path test via STM32 MMIO writes.
- **Dependencies:** qtest IRQ intercept APIs, board-specific GPIO register addresses.
- **Integration role:** Validates both logical shift-chain behavior and machine wiring between MCU GPIO and DM163 inputs.
- **Risks:** Hardcoded SoC MMIO addresses and board pin mapping make tests sensitive to board model changes.
- **Study notes:** `test_dm163_gpio_connection()` is valuable for diagnosing integration regressions distinct from device-core logic.

