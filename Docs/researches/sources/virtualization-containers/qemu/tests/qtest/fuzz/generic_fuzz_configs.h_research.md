# Research: sources/virtualization-containers/qemu/tests/qtest/fuzz/generic_fuzz_configs.h

Source group: `group-036897-326ef48a1e3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/fuzz.c`
- **Purpose:** Core libFuzzer driver for QEMU qtest fuzzing; selects a fuzz target, boots QEMU in-process, and dispatches each input.
- **Important symbols/config:**
  - `FuzzTargetList`, `fuzz_add_target()`, `fuzz_get_target()` for target registry/lookup.
  - `LLVMFuzzerInitialize`, `LLVMFuzzerTestOneInput`, `LLVMFuzzerCustomCrossOver` are libFuzzer entrypoints.
  - Env/config knobs: `--fuzz-target=...`, executable suffix `-target-...`, `FUZZ_SERIALIZE_QTEST`, `QTEST_LOG=fuzz`.
- **Dependencies:** qtest inproc server/client, QEMU module init (`MODULE_INIT_*`), main loop, runstate reset, RCU, `wordexp()` for argv splitting.
- **Integration role:** Central orchestrator used by all target implementations (`generic_fuzz`, `virtio_*`, `i440fx`, etc.) via shared `FuzzTarget` callbacks.
- **Risks:** global mutable state (not thread-safe), `wordexp()` on generated cmdline can be fragile, no explicit teardown of allocated target copies, signal handler reset assumptions.
- **Study notes:** Follow lifecycle: register targets via module init -> parse target -> `qemu_init()` -> per-input `pre_fuzz` once -> target `fuzz()` loop.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/fuzz.h`
- **Purpose:** Public interface/contract for fuzz targets in this subsystem.
- **Important symbols/config:**
  - `FuzzTarget` struct callback surface: `get_init_cmdline`, `pre_vm_init`, `pre_fuzz`, `fuzz`, `crossover`, `opaque`.
  - APIs: `fuzz_add_target`, `fuzz_reset`, `flush_events`, `fuzz_qtest_set_serialize`.
- **Dependencies:** GLib types (`GString`), qtest types (`QTestState`), libFuzzer ABI symbols.
- **Integration role:** Shared header every fuzz target includes; defines how target modules register themselves with the common driver.
- **Risks:** callback contracts are mostly convention-based (NULLability documented, not strongly enforced except by usage).
- **Study notes:** This file is the best starting point to understand extension points before reading concrete targets.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/generic_fuzz.c`
- **Purpose:** Generic device fuzzer that converts bytes into MMIO/PIO/PCI ops, DMA pattern directives, and clock steps against selected QOM objects.
- **Important symbols/config:**
  - Opcode set: `OP_IN/OUT/READ/WRITE/PCI_*`, DMA pattern ops, `OP_CLOCK_STEP`.
  - Input framing via `SEPARATOR` (`"FUZZ"`), parsed in `generic_fuzz()`.
  - Env knobs: `QEMU_FUZZ_ARGS`, `QEMU_FUZZ_OBJECTS`, optional `QEMU_AVOID_DOUBLE_FETCH`, `QTEST_LOG=fuzz`.
  - DMA machinery: `fuzz_dma_read_cb`, `dma_regions`, `dma_patterns`, `avoid_double_fetches`.
- **Dependencies:** QOM traversal, memory API (`AddressSpace`, `FlatView`, `MemoryRegion`), libqos PCI helpers, sparse memory backing, qtest wrappers.
- **Integration role:** Registers `generic-fuzz` and many predefined variants; acts as broad “any device” target for command-line/object-pattern driven fuzzing.
- **Risks:**
  - Heavy global mutable state (`qts_global`, hash/arrays, pattern index).
  - Potential non-termination hazard in `get_io_address()` retry loop when indexed region is not found but partial matches exist.
  - Fuzz stability/coverage tradeoff from avoiding double-fetches and per-command DMA suppression.
- **Study notes:** Most value is in understanding `generic_pre_fuzz()` object discovery and `fuzz_dma_read_cb()` behavior, since they strongly shape reachable bug classes.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/generic_fuzz_configs.h`
- **Purpose:** Predefined `generic-fuzz-*` configurations (machine/device args + object match patterns).
- **Important symbols/config:**
  - `generic_fuzz_config` fields: `name`, `args`, `objects`, optional dynamic `argfunc`.
  - `predefined_configs[]` provides many device families (virtio, NICs, USB, storage, audio, chipset profiles).
  - `generic_fuzzer_virtio_9p_args()` creates temp backing directory dynamically.
- **Dependencies:** GLib (`g_strdup_printf`, temp dir helpers), consumed by `generic_fuzz_predefined_config_cmdline()`.
- **Integration role:** Expands one generic engine into many target names without duplicating fuzzer logic.
- **Risks:** very broad object patterns (`*`) can increase nondeterminism/noise; config string correctness is critical (some entries are easy to mis-specify due to long concatenations).
- **Study notes:** Treat this as fuzz campaign presets; object glob quality often matters as much as device CLI args.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/i440fx_fuzz.c`
- **Purpose:** Specialized fuzzing for i440FX PCI host bridge config accesses (raw qtest and libqos-assisted modes).
- **Important symbols/config:**
  - I/O ports `0xcf8/0xcfc`.
  - Action decoding (`WRITE*/READ*`) in fixed-size records.
  - Targets: `i440fx-qtest-reboot-fuzz`, `i440fx-qos-noreset-fuzz`.
- **Dependencies:** qtest I/O helpers, libqos PCI bus APIs, `fuzz_add_qos_target()`.
- **Integration role:** Focused chipset-target complement to generic fuzzing; exercises PCI config path via two execution styles.
- **Risks:** `i440fx-qos-noreset-fuzz` keeps persistent bus state across inputs; state carryover can hide/reveal bugs non-deterministically. Description text for qos target appears inconsistent with behavior.
- **Study notes:** Compare qtest reboot-reset mode vs qos persistent mode to understand isolation-vs-throughput tradeoff.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/meson.build`
- **Purpose:** Build wiring for fuzz subsystem and target-specific compilation.
- **Important symbols/config:**
  - Guard: `if not get_option('fuzzing') subdir_done()`.
  - Adds common sources (`fuzz.c`, `qos_fuzz.c`, `qtest_wrappers.c`) and optional target sources by config flags.
  - Link-time wrapping: `-Wl,-wrap,qtest_*` to route calls through `qtest_wrappers.c`.
- **Dependencies:** Meson options/config symbols (`CONFIG_I440FX`, `CONFIG_VIRTIO_*`), fuzz linker flags.
- **Integration role:** Ensures serialization-bypass wrappers are globally applied and only supported targets are built.
- **Risks:** Missing/incorrect wrap flags would silently change runtime semantics (protocol vs direct memory/I/O path).
- **Study notes:** This file explains why wrapper functions are effective without callsite changes.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/qos_fuzz.c`
- **Purpose:** Bridge between fuzz targets and libqos graph/test-path machinery.
- **Important symbols/config:**
  - Globals: `fuzz_qos_obj`, `fuzz_qos_alloc`, `fuzz_path_vec`, `current_path`.
  - `fuzz_add_qos_target()` registers fuzz target and injects `get_init_cmdline = qos_get_cmdline`.
  - `walk_path()` reconstructs command line from graph edges/nodes and picks target-matching path.
- **Dependencies:** QMP machine/type queries, libqos graph internals, object allocation helpers.
- **Integration role:** Enables virtio/i440fx qos targets to auto-derive valid machine/device setup from qgraph rather than hand-written CLI.
- **Risks:** path selection is name-driven and global; ambiguous names or multiple matches can be brittle. Global mutable state is not re-entrant/thread-safe.
- **Study notes:** Read this with libqos qgraph docs to understand how interface-based test paths become concrete QEMU command lines.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/qos_fuzz.h`
- **Purpose:** Header for qos-assisted fuzz helper APIs and shared globals.
- **Important symbols/config:** `fuzz_add_qos_target()`, `qos_init_path()`, exported `fuzz_qos_obj`/`fuzz_qos_alloc`.
- **Dependencies:** `fuzz.h`, libqos graph types.
- **Integration role:** Used by qos-based fuzz targets (`virtio_*`, i440fx qos mode) to initialize object graphs before fuzz loops.
- **Risks:** exposes mutable globals, so ordering of `qos_init_path()` and fuzz calls is critical.
- **Study notes:** Minimal API surface; behavior is mostly implemented in `qos_fuzz.c`.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/qtest_wrappers.c`
- **Purpose:** Linker-wraps qtest APIs to switch between serialized ASCII qtest protocol and direct in-process CPU/address-space operations.
- **Important symbols/config:**
  - `serialize` flag toggled by `fuzz_qtest_set_serialize(bool)`.
  - `__wrap_qtest_*` vs `__real_qtest_*` dual path for I/O/MMIO/mem helpers.
- **Dependencies:** CPU port I/O helpers (`cpu_in/out*`), address-space read/write, `first_cpu->as`, linker `-Wl,-wrap`.
- **Integration role:** Performance and reproducer mode switch used by all fuzz targets through shared qtest callsites.
- **Risks:** `__wrap_qtest_memset()` allocates buffer and does not free it (leak on non-serialized path). Direct path may diverge from qtest protocol timing/logging behavior.
- **Study notes:** Critical for interpreting fuzz performance vs traceability (`FUZZ_SERIALIZE_QTEST=1`).

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/virtio_blk_fuzz.c`
- **Purpose:** Fuzz virtio-blk virtqueues and feature negotiation bits.
- **Important symbols/config:**
  - Input format: optional leading `uint64_t` feature mask + repeated `vq_action` records.
  - Queue setup in `qvirtio_blk_init()`; queue submission/kick in `virtio_blk_fuzz()`.
  - Target: `virtio-blk-flags-fuzz` via qos path and per-test temp drive setup.
- **Dependencies:** libqos virtio-blk/virtqueue APIs, `fuzz_qos_alloc`, temporary file backing (`g_file_open_tmp`, `ftruncate`).
- **Integration role:** Device-specific high-value target built on generic qos fuzz infrastructure.
- **Risks:** repeated re-init with static `queues` may leak/retain prior allocations; direct `*(uint64_t *)Data` may be unaligned on strict architectures.
- **Study notes:** Good example of structured grammar for virtqueue fuzzing with controllable kick behavior.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/virtio_net_fuzz.c`
- **Purpose:** Fuzz virtio-net queue operations, including optional injected RX traffic via socket backend; optionally waits for used descriptors.
- **Important symbols/config:**
  - Queues: RX/TX/CTRL indices.
  - `virtio_net_fuzz_multi()` parses `vq_action` and either writes to socket or enqueues buffers.
  - Target: `virtio-net-socket-check-used` with setup hook creating `socketpair`.
- **Dependencies:** libqos virtio-net, qtest clock stepping, UNIX socketpair, queue ISR/status checks.
- **Integration role:** Adds asynchronous/network-behavior coverage not captured by pure MMIO fuzzing.
- **Risks:** potential FD lifecycle leakage (`sockfds` persistent), timeout assertion can create false positives under slow paths, repeated dual `qvirtqueue_add()` per action may distort workload.
- **Study notes:** The used-ring wait loop is key for bug signal quality but can reduce throughput.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz/virtio_scsi_fuzz.c`
- **Purpose:** Fuzz virtio-scsi queues and feature flags, similar to blk target but with device-specific queue count/config.
- **Important symbols/config:**
  - `qvirtio_scsi_init()` reads queue count from config, sets up `num_queues + 2` queues.
  - Input format mirrors blk (`uint64_t` mask + `vq_action` stream).
  - Target: `virtio-scsi-flags-fuzz` with injected test drive/device setup.
- **Dependencies:** libqos virtio-scsi, virtqueue APIs, qtest memwrite/kick/reset.
- **Integration role:** SCSI-specific virtio coverage in the same qos fuzz framework.
- **Risks:** queue selector uses modulo `num_queues`, so extra control/event queues may get under-covered; same unaligned `uint64_t` cast risk as blk path.
- **Study notes:** Compare with blk target to spot shared patterns and possible shared hardening opportunities.

