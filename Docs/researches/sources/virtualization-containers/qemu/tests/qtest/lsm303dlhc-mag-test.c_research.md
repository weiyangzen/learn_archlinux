# Research: sources/virtualization-containers/qemu/tests/qtest/lsm303dlhc-mag-test.c

Source group: `group-036892-8f9544657985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qtest/libqmp.c`
- **Purpose:** Low-level QMP transport helpers for qtests: send formatted JSON (optionally with passed FDs), receive/parse one JSON response, and assert error-shape utilities.
- **Important symbols/config:**
  - `qmp_fd_receive()` reads byte-by-byte and feeds `JSONMessageParser` until one complete `QDict`.
  - `_qmp_fd_vsend_fds()` builds JSON via `qobject_from_vjsonf_nofail()`, appends newline workaround, sends via socket.
  - `socket_send_fds()` (`SCM_RIGHTS`, non-Windows) for `getfd/add-fd` style commands.
  - `qmp_rsp_is_err()`, `qmp_expect_error_and_unref()` are response-shape helpers.
- **Dependencies:** `qemu_send_full`, POSIX sockets/`sendmsg`, QAPI/QObject JSON parser/serializer, GLib asserts/logging.
- **Integration role:** Backend used by `libqtest.c` QMP wrappers (`qtest_qmp*`), central for all tests issuing monitor commands.
- **Risks/study notes:** hard-abort behavior on parse/socket failures; byte-wise `recv` is simple but inefficient; `SOCKET_MAX_FDS` cap and strict assertions mean fuzz/error-path tests must respect limits.

---

### `sources/virtualization-containers/qemu/tests/qtest/libqmp.h`
- **Purpose:** Public API for `libqmp.c` helpers.
- **Important symbols/config:** declarations for send/receive variants (`qmp_fd*`, `*_raw`, `*_fds`) and error helpers; `G_GNUC_PRINTF` annotations enforce format correctness.
- **Dependencies:** `QDict`/QObject types and varargs.
- **Integration role:** Included by `libqtest.h` and consumed by qtest infrastructure/tests.
- **Risks/study notes:** ownership conventions matter (`qmp_rsp_is_err()` consumes/unrefs `rsp`).

---

### `sources/virtualization-containers/qemu/tests/qtest/libqtest-single.h`
- **Purpose:** Convenience single-instance wrappers around `libqtest` using global `QTestState *global_qtest`.
- **Important symbols/config:** inline shims (`qtest_start/end`, `qmp`, `out*/in*`, `read*/write*`, `clock_step*`, IRQ helpers).
- **Dependencies:** `libqtest.h`.
- **Integration role:** Simplifies test code that only needs one VM instance (common in device tests).
- **Risks/study notes:** global mutable state; not suited for parallel multi-VM test logic unless carefully isolated.

---

### `sources/virtualization-containers/qemu/tests/qtest/libqtest.c`
- **Purpose:** Core qtest harness implementation: spawn/attach QEMU, connect qtest/QMP sockets, process lifecycle, command I/O, QMP event handling, capability probing, and test utility APIs.
- **Important symbols/config:**
  - `QTestState` fields: fds, process state, endianness, IRQ cache, pending QMP events, callbacks.
  - Startup path: `qtest_qemu_args()` → `qtest_init_internal()` → `qtest_connect()` → optional `qtest_qmp_handshake()`.
  - QMP path: `qtest_qmp*`, event queue/callback (`qtest_qmp_set_event_callback`, `qtest_qmp_eventwait*`).
  - Text qtest protocol parsing via `qtest_rsp_args()` including async `IRQ raise/lower`.
  - Feature probes/caches: machines, CPU models, QOM concrete type checks (`qtest_has_*`).
  - Process safety: SIGABRT hook list to kill child QEMU on abort.
- **Dependencies:** GLib hooks/test APIs, POSIX/Windows process+socket APIs, QAPI/QObject, qemu utility helpers.
- **Integration role:** Foundational runtime for almost every qtest C file; abstracts transport and lifecycle from test logic.
- **Risks/study notes:** many `g_assert/abort` fast-fail paths; command-line args are shell-evaluated (`-c`), so quoting discipline is critical; static caches (`machines`, `cpus`) are process-global; event consumption order can affect tests if callbacks and waiters mix.

---

### `sources/virtualization-containers/qemu/tests/qtest/libqtest.h`
- **Purpose:** Public API for qtest harness and utilities.
- **Important symbols/config:** lifecycle (`qtest_init*`, `qtest_quit`), QMP send/recv/assertion helpers, memory/PIO accessors, IRQ interception, clock stepping, machine/device capability probes, module loading, in-proc mode, image helpers.
- **Dependencies:** QObject/QDict/QList, `libqmp.h`, GLib test framework.
- **Integration role:** Primary contract used by all qtest source files.
- **Risks/study notes:** rich API with mixed ownership/consumption semantics; docs clarify many but not all lifetime expectations.

---

### `sources/virtualization-containers/qemu/tests/qtest/lpc-ich9-test.c`
- **Purpose:** Regression test for ICH9 LPC/ACPI register path (LP bug reference in test name).
- **Important symbols/config:** boots `-M q35`; writes PCI config via ports `0xcf8/0xcfc`, then PM I/O write.
- **Dependencies:** `libqtest`.
- **Integration role:** Narrow crash/assert regression coverage on x86/q35.
- **Risks/study notes:** architecture-gated in `main` (`i386`/`x86_64` only); validates stability (no crash) more than deep functional output.

---

### `sources/virtualization-containers/qemu/tests/qtest/lsm303dlhc-mag-test.c`
- **Purpose:** libqos I2C functional test for LSM303DLHC magnetometer model.
- **Important symbols/config:** register constants; QMP helpers for QOM properties (`mag-x/y/z`, `temperature`); tests `send_and_receive`, `reg_wraparound`; node id/address (`id=lsm303dlhc_mag-test`, `0x1e`).
- **Dependencies:** `libqtest-single`, `libqos/qgraph`, `libqos/i2c`, QMP/QDict.
- **Integration role:** Verifies consistency between QOM-set physical values and raw register/I2C behavior including wrapping and quantization.
- **Risks/study notes:** comments include conversion assumptions; good reference for mixed QMP+bus-path validation style.

---

### `sources/virtualization-containers/qemu/tests/qtest/m48t59-test.c`
- **Purpose:** RTC tests (M48T59/M48T08) for time encoding correctness and register fuzz stability.
- **Important symbols/config:** RTC register map; MMIO/IOIO access abstraction; `base_setup()` currently only configures `sparc` (`SS-5`); `-rtc clock=vm`.
- **Dependencies:** `libqtest`, libc time APIs.
- **Integration role:** Architecture-specific board RTC validation and crash-resistance fuzzing.
- **Risks/study notes:** timing test is guarded by `g_test_slow()` and allows wiggle; timezone/DST handling via localtime+`mktime` can be environment-sensitive.

---

### `sources/virtualization-containers/qemu/tests/qtest/machine-none-test.c`
- **Purpose:** Ensure `-machine none` works with an architecture-specific `-cpu` CLI.
- **Important symbols/config:** `cpus_map[]` from arch to CPU model; sends QMP `quit` and asserts success.
- **Dependencies:** `libqtest`, `qemu/cutils`.
- **Integration role:** broad smoke test across many targets for CLI acceptance and minimal machine bring-up.
- **Risks/study notes:** missing arch mapping only warns/returns (doesn’t fail), potentially hiding coverage gaps.

---

### `sources/virtualization-containers/qemu/tests/qtest/max34451-test.c`
- **Purpose:** Extensive PMBus/I2C model tests for MAX34451.
- **Important symbols/config:** default constants; per-page behavior (`MAX34451_NUM_PWR_DEVICES=16`, temp pages start at 16); custom little-endian PMBus 16-bit helpers.
- **Dependencies:** `hw/i2c/pmbus_device.h`, `libqtest-single`, `libqos` I2C graph, QMP/QNum, PMBus status bits.
- **Integration role:** Validates default state, RW/RO register behavior, QOM<->I2C coherence, page broadcast semantics, and fault signaling.
- **Risks/study notes:** page handling and endian conversion are critical; tests encode many device contract details useful for future regression triage.

---

### `sources/virtualization-containers/qemu/tests/qtest/megasas-test.c`
- **Purpose:** Fuzz-style regression for MegaRAID command path (historical NULL deref).
- **Important symbols/config:** libqos PCI driver wrapper `QMegasas`; crafts context buffer and writes command doorbell/MMIO.
- **Dependencies:** `libqtest`, `libqos/qgraph`, `libqos/pci`, endian helpers.
- **Integration role:** Minimal reproducer-style negative test under qos graph (`dcmd/pd-get-info/fuzz`).
- **Risks/study notes:** primarily “no crash” style; depends on specific descriptor layout assumptions.

---

### `sources/virtualization-containers/qemu/tests/qtest/meson.build`
- **Purpose:** Build/test matrix definition for qtests across targets and features.
- **Important symbols/config:**
  - `slow_qtests` timeout/priority overrides.
  - Per-target lists (`qtests_i386`, `qtests_arm`, etc.) gated by config options and host conditions.
  - `qos_test_ss` source set for aggregated `qos-test`.
  - `qtests` map adds extra per-test sources/deps.
  - Environment setup (`QTEST_QEMU_BINARY`, optional `QTEST_QEMU_IMG`, etc.) and `test()` registration loop.
- **Dependencies:** Meson options, discovered deps (`slirp`, `gnutls`, `dbus`, etc.), config key maps.
- **Integration role:** Central orchestration that decides what gets built/run for each softmmu target.
- **Risks/study notes:** conditional complexity can silently drop tests; this file is the authoritative source for coverage differences across CI/build variants.

---

### `sources/virtualization-containers/qemu/tests/qtest/microbit-test.c`
- **Purpose:** Board-level tests for Microbit/nRF51 peripherals: UART, I2C, NVMC flash/UICR, GPIO, timer.
- **Important symbols/config:** direct MMIO register usage via nRF51 header constants; serial socket via `qtest_init_with_serial`; timer tests use virtual clock stepping.
- **Dependencies:** `libqtest`, nRF51 device headers, socket APIs.
- **Integration role:** End-to-end-ish peripheral behavior checks on `-M microbit`, combining IRQ stimulation/interception and register-level assertions.
- **Risks/study notes:** UART polling timeout is long (up to 10 min); some checks are behavioral with implicit model timing assumptions.

---

### `sources/virtualization-containers/qemu/tests/qtest/migration-test.c`
- **Purpose:** Migration test-suite entrypoint and option plumbing.
- **Important symbols/config:** parses `--full` flag, stores in `MigrationTestEnv`, initializes QOM modules, registers migration sub-suites (`tls/compression/postcopy/file/precopy/cpr/misc/colo`), cleans env.
- **Dependencies:** `migration/framework.h`, module init.
- **Integration role:** top-level launcher for many migration test components.
- **Risks/study notes:** asserts `g_test_run()==0`; cleanup return is final process code.

---

### `sources/virtualization-containers/qemu/tests/qtest/modules-test.c`
- **Purpose:** Smoke-load dynamically built modules via `qtest_module_load`.
- **Important symbols/config:** `common_args="-nodefaults -machine none"`; `modules[]` compile-time-conditional pairs (`prefix`,`name`).
- **Dependencies:** `libqtest`, compile-time module config macros.
- **Integration role:** ensures loadable module linkage/registration works in test environment.
- **Risks/study notes:** coverage strictly follows compile-time feature flags; no deep post-load functional validation.

---

### `sources/virtualization-containers/qemu/tests/qtest/ne2000-test.c`
- **Purpose:** Registers a libqos PCI node/driver for `ne2k_pci`.
- **Important symbols/config:** `QNe2k_pci` wrapper, `ne2k_pci_create/get_driver`, graph node wiring with fixed PCI address.
- **Dependencies:** `libqos/qgraph`, `libqos/pci`, `libqtest`.
- **Integration role:** infrastructure node likely consumed by broader qos graph tests rather than standalone assertions.
- **Risks/study notes:** no explicit test body here; value is graph composition.

---

### `sources/virtualization-containers/qemu/tests/qtest/netdev-socket.c`
- **Purpose:** Functional tests for `-netdev stream` and `-netdev dgram` transports across inet/unix/fd variants, reconnect semantics, and emitted events.
- **Important symbols/config:**
  - `EXPECT_STATE` polls `info network` HMP output until expected.
  - Helpers for free port allocation (IPv4/IPv6).
  - Event validators: `NETDEV_STREAM_CONNECTED` / `DISCONNECTED` with `SocketAddress` visitor decode.
  - Platform-conditional tests (AF_UNIX, Linux abstract socket, multicast exclusions).
- **Dependencies:** `libqtest`, socket helpers, QAPI socket visitor types, POSIX socket ops.
- **Integration role:** validates backend networking CLI/runtime state machine and event flow independent of guest NIC model.
- **Risks/study notes:** string-matching HMP output is brittle to format changes; timing-sensitive polling (`CONNECTION_TIMEOUT`).

---

### `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_adc-test.c`
- **Purpose:** Register/behavior tests for NPCM7xx ADC model (conversion, refs, interrupts, reset timing, calibration).
- **Important symbols/config:** CON register bitfields, clock/ref constants, calibration formula, QOM property setters for channel inputs/vref.
- **Dependencies:** `libqtest`, virtual clock stepping, QMP/QOM.
- **Integration role:** validates analog model math and timing-driven state transitions on `-machine quanta-gsj`.
- **Risks/study notes:** many assertions depend on modeled cycle counts and calibration ranges; watch for off-by-one timing regressions.

---

### `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_emc-test.c`
- **Purpose:** Deep tests for NPCM7xx Ethernet MAC modules: reset defaults, TX/RX descriptor DMA flows, IRQ/status behavior, oversize packet signaling.
- **Important symbols/config:** extensive register/bit definitions; tx/rx descriptor structs with endianness conversions; module list (2 EMC instances with distinct IRQ/base).
- **Dependencies:** `libqos`, `libqtest`, sockets (`socketpair`), iov helpers, endian/bit ops.
- **Integration role:** high-value hardware-model verification at descriptor + packet path level, including host socket integration.
- **Risks/study notes:** non-Windows-heavy; timeout-based waits can be flaky under load; descriptor ownership/status semantics are key debugging anchors.

---

### `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_gpio-test.c`
- **Purpose:** Behavioral tests for NPCM7xx GPIO blocks (data path, pulls, OE/OD, polarity, input mask, temp lock, event/IRQ logic).
- **Important symbols/config:** register offsets/macros; per-controller base/IRQ mapping (`8` devices); uses `libqtest-single` convenience API and global state.
- **Dependencies:** `libqtest-single` (`readl/writel` shortcuts), IRQ intercept via GIC path.
- **Integration role:** validates pin-state combinational logic and event interrupt masking/clearing semantics on `npcm750-evb`.
- **Risks/study notes:** relies on controller unlock sequence constants; event tests use precise bit transitions and are sensitive to model semantic changes.

