# Research: sources/virtualization-containers/qemu/hw/cxl/cxl-component-utils.c

Source group: `group-036233-be4df58505dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/cxl/cxl-cdat.c`
- **Purpose:** Builds or loads CXL CDAT tables for DOE exposure in `CXLComponentState`, including checksum handling and entry caching.
- **Important symbols/config:**
  - `cdat_len_check()` validates subtable type/length combinations (`CDAT_TYPE_*`).
  - `ct3_build_cdat()` calls `cdat->build_cdat_table(...)`, computes `CDATTableHeader`, checksum, and `CDATEntry[]`.
  - `ct3_load_cdat()` parses binary file, validates structure boundaries, warns (not fails) on checksum mismatch.
  - Lifecycle: `cxl_doe_cdat_init()`, `cxl_doe_cdat_update()`, `cxl_doe_cdat_release()`.
- **Dependencies:** GLib alloc/file APIs (`g_file_get_contents`, `g_new0`, `g_autofree`), QEMU error/warn paths, CXL struct definitions from `hw/cxl/cxl.h`.
- **Integration role:** Feeds parsed/built CDAT entries into CXL component DOE logic; supports delayed build (`to_update`) when topology data is unavailable at init.
- **Risks:** Heavy use of `assert()` for structural checks can hard-abort on malformed internal data; checksum mismatch only logs warning for file-backed tables.
- **Study notes:** Follow call sites that assign `build_cdat_table` / `free_cdat_table`; check ownership transitions via `g_steal_pointer` and release path symmetry.

---

### `sources/virtualization-containers/qemu/hw/cxl/cxl-component-utils.c`
- **Purpose:** Shared utilities for CXL component-register modeling (HDM, RAS, BI, DVSEC creation, register block setup).
- **Important symbols/config:**
  - Encoding helpers: `cxl_decoder_count_enc/dec()`, `cxl_decode_ig()`, `cxl_interleave_ways_enc/dec()`, `cxl_interleave_granularity_enc()`.
  - MMIO handlers: `cxl_cache_mem_read_reg()` / `cxl_cache_mem_write_reg()` with write masks and special handlers (`dumb_hdm_handler`, `bi_handler`).
  - Initialization: `cxl_component_register_init_common()` populates capability headers based on `enum reg_type` and `bi` flag.
  - `cxl_component_create_dvsec()` adds PCIe DVSEC and per-type write masks.
- **Dependencies:** QEMU memory-region APIs, PCI config capability helpers, field macros (`FIELD_DP32/EX32`, `ARRAY_FIELD_DP32`), virtual clock for commit timing.
- **Integration role:** Centralizes register semantics reused by host bridges, ports, devices, and switch components.
- **Risks:** “Dumb” HDM commit behavior is simplified vs hardware; 8-byte cache-mem access is unimplemented; correctness depends on accurate write masks and offsets.
- **Study notes:** Correlate register offsets/macros in `cxl.h` with spec sections referenced in comments (r3.1/r3.2).

---

### `sources/virtualization-containers/qemu/hw/cxl/cxl-device-utils.c`
- **Purpose:** Implements device-side CXL MMIO register blocks (caps/device/mailbox/memdev), including mailbox doorbell execution path.
- **Important symbols/config:**
  - Read/write dispatch: `caps_reg_read`, `dev_reg_read`, `mailbox_reg_read/write`, `mdev_reg_read`.
  - `mailbox_reg_write()` handles doorbell, copies payload, calls `cxl_process_cci_message()`, writes status/return length, clears doorbell.
  - Region ops: `caps_ops`, `dev_ops`, `mailbox_ops`, `mdev_ops`; region composition in `cxl_device_register_block_init()`.
  - Init helpers: `cxl_device_register_init_t3()`, `cxl_device_register_init_swcci()`, mailbox/device/memdev defaults.
  - `cxl_device_get_timestamp()` computes virtual-time-based timestamp.
- **Dependencies:** `CXLCCI`, QEMU object type checks (`TYPE_CXL_TYPE3`, `TYPE_CXL_SWITCH_MAILBOX_CCI`), MSI metadata fields, mailbox constants.
- **Integration role:** Bridge between guest MMIO and mailbox command engine; backs both Type-3 memory devices and switch mailbox CCI function.
- **Risks:** Type-dispatch fallthrough returns 0 silently for unknown interface types; payload copying assumes bounded `len_in`; concurrent background status relies on lock discipline in CCI paths.
- **Study notes:** Pair this file with `cxl-mailbox-utils.c` to understand full command execution and BG completion flow.

---

### `sources/virtualization-containers/qemu/hw/cxl/cxl-events.c`
- **Purpose:** Manages CXL event logs (insert/get/clear/discard) and interrupt assertion for Type-3 devices.
- **Important symbols/config:**
  - Queue primitives over `QSIMPLEQ`: head/next/count/empty helpers.
  - Overflow model uses artificial cap `CXL_TEST_EVENT_OVERFLOW` and tracks first/last overflow timestamps.
  - `cxl_event_insert()` assigns monotonic 16-bit handles (skips 0) and timestamps from `cxl_device_get_timestamp()`.
  - `cxl_event_get_records()` sets `MORE_RECORDS`/`OVERFLOW` flags; `cxl_event_clear_records()` enforces temporal-order handle clearing semantics.
  - `cxl_event_irq_assert()` emits MSI/MSI-X per enabled non-empty log.
- **Dependencies:** `cxl_event_set_status()` from device utils, PCI MSI/MSI-X helpers, dynamic-capacity event helpers.
- **Integration role:** Backend for mailbox Events commands and DC/sparing event producers.
- **Risks:** Overflow is test-oriented and low (8 records); count operations are O(n) and repeated in hot paths.
- **Study notes:** Check how `irq_enabled` is configured via mailbox policy commands in `cxl-mailbox-utils.c`.

---

### `sources/virtualization-containers/qemu/hw/cxl/cxl-host-stubs.c`
- **Purpose:** Stub implementation for host CXL hooks when full host support is not linked.
- **Important symbols/config:** No-op versions of `cxl_fmws_link_targets`, `cxl_machine_init`, `cxl_hook_up_pxb_registers`, `cxl_fmws_update_mmio`; passthrough `cxl_fmws_set_memmap()`; `cxl_fmws_get_all_sorted()` aborts (`g_assert_not_reached`).
- **Dependencies:** Same public host APIs as real implementation.
- **Integration role:** Satisfies link/build paths without enabling actual CXL host-memory-window logic.
- **Risks:** Any runtime path that expects `cxl_fmws_get_all_sorted()` under stub build will crash.
- **Study notes:** Verify build selection in `meson.build` to see when stubs are active.

---

### `sources/virtualization-containers/qemu/hw/cxl/cxl-host.c`
- **Purpose:** Real CXL host-side configuration and fixed memory window (CFMWS) routing for machine-level CXL setup.
- **Important symbols/config:**
  - Machine properties: `"cxl"` and `"cxl-fmw"` (`machine_get/set_*`).
  - FMW creation/config: `cxl_fixed_memory_window_config()` validates size/interleave and stores unresolved targets.
  - Target resolution: `cxl_fmws_link_targets()` resolves to `TYPE_PXB_CXL_DEV`.
  - Routing core: `cxl_cfmws_find_device()` + `cxl_hdm_find_target()` decode address to downstream Type-3 device (supports one switch level).
  - MMIO window ops: `cfmws_ops` delegates reads/writes to `cxl_type3_read/write`; invalid reads return poison (`MEMTX_ERROR`), writes silently ignored.
  - Host bridge hookup: `cxl_hook_up_pxb_registers()` enforces `cxl=on` if CXL root buses exist.
- **Dependencies:** QOM traversal, PCIe topology helpers (`pcie_find_port_*`, bridge sec bus), component cache-mem decoder registers.
- **Integration role:** Connects machine options and topology to address decoding and memory transaction forwarding.
- **Risks:** Limited topology assumptions (single-level switch); unresolved/ambiguous target paths fail; decoder must be COMMITTED or routing fails.
- **Study notes:** Read alongside `hw/pci-bridge/pci_expander_bridge` and Type-3 read/write paths for end-to-end host-to-device access.

---

### `sources/virtualization-containers/qemu/hw/cxl/cxl-mailbox-utils.c`
- **Purpose:** Main CXL mailbox/CCI command engine for Type-3 devices, switch CCIs, tunneled commands, background ops, poison/media ops, features, firmware, and dynamic capacity.
- **Important symbols/config:**
  - Command-set tables: `cxl_cmd_set`, `cxl_cmd_set_dcd`, `cxl_cmd_set_sw`, `cxl_cmd_set_fm_dcd`, plus LD/MCTP subsets.
  - Dispatcher: `cxl_process_cci_message()` validates payload length, BG exclusivity, media-disabled restrictions, then executes handler.
  - BG engine: `bg_timercb()` tracks completion percentage and finalizes ops (`__do_firmware_xfer`, `__do_sanitization`, `__do_sanitize`, `__do_scan_media`).
  - Event-related handlers bridge to `cxl-events.c`; policy toggles per-log IRQ mode.
  - Rich management coverage: identify/logs/features, maintenance, alerts, sanitize/media operations, poison list lifecycle, scan media, DCD extent workflows, FMAPI DCD commands.
  - CCI lifecycle/setup: `cxl_init_cci`, `cxl_destroy_cci`, `cxl_add_cci_commands`, `cxl_initialize_mailbox_*`.
- **Dependencies:** Broad cross-module use (`cxl.h`, events, ports, MSI/MSI-X, host memory backends, range/bitmap APIs, UUID helpers, timers, QOM type checks).
- **Integration role:** Core control-plane implementation for CXL management semantics exposed via mailbox registers in device/switch functions.
- **Risks:**
  - Very large stateful surface; easy for edge-case regressions (partial transfers, list overflow, concurrent BG and mailbox interactions).
  - Some behaviors are intentionally simplified or partial (`LOG_UNIMP`, fixed limits, approximated timings).
  - Multiple validation layers (extent lists, DPA bounds, region bitmap constraints) are complex and error-prone.
- **Study notes:** Start with `cxl_process_cci_message()` and command table wiring, then deep-dive by domain: events, sanitize/media+poison, DCD/FMAPI.

---

### `sources/virtualization-containers/qemu/hw/cxl/meson.build`
- **Purpose:** Build wiring for CXL sources.
- **Important symbols/config:**
  - `system_ss.add(when: 'CONFIG_CXL', if_true: files(...))` includes full implementations.
  - `stub_ss.add(files('cxl-host-stubs.c'))` always builds host stubs for non-CXL or unresolved linkage contexts.
- **Dependencies:** Meson `system_ss` / `stub_ss` source sets and `CONFIG_CXL` feature flag.
- **Integration role:** Selects real host implementation vs stubs at build/link composition level.
- **Risks:** Misconfigured `CONFIG_CXL` can leave runtime paths with stubbed behavior unexpectedly.
- **Study notes:** Confirm which targets consume `stub_ss` vs `system_ss` in top-level QEMU Meson files.

---

### `sources/virtualization-containers/qemu/hw/cxl/switch-mailbox-cci.c`
- **Purpose:** PCIe function model for CXL Switch Mailbox CCI device.
- **Important symbols/config:**
  - Device reset: `cswmbcci_reset()` reinitializes switch mailbox register state.
  - Realize path: validates `target` USP link, sets endpoint capability, initializes CXL device register BAR, creates Register Locator DVSEC, binds shared `usp->swcci`, initializes mailbox command set via `cxl_initialize_mailbox_swcci()`.
  - QOM/PCI metadata in `cswmbcci_class_init()` (vendor/device IDs, class code `0x0c0b`, non-user-created behavior inherited via normal PCI creation).
- **Dependencies:** PCIe endpoint/DVSEC helpers, `CXLUpstreamPort`, shared `CXLCCI`, device register init from `cxl-device-utils.c`.
- **Integration role:** Exposes switch-management mailbox as a separate PCI function tied to an upstream port target.
- **Risks:** Hard dependency on valid `target`; exit path currently no cleanup logic (“Nothing to do here yet”).
- **Study notes:** Track how `usp->swcci` is provisioned and how host discovers/addresses this function in topology.

