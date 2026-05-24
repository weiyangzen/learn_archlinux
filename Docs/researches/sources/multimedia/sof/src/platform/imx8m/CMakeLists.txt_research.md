# Research: sources/multimedia/sof/src/platform/imx8m/CMakeLists.txt

Source group: `group-025972-a0a7ba142086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/imx8m/CMakeLists.txt`
- **Purpose**: Minimal platform build hook for i.MX8M in SOF; pulls in platform library subtree and registers platform source.
- **Important symbols/config**:
  - `add_subdirectory(lib)`: includes platform-specific library code under `lib/`.
  - `add_local_sources(sof platform.c)`: compiles `platform.c` into the `sof` target.
- **Dependencies**: Relies on CMake helpers/macros defined by the parent SOF build system (`add_local_sources` is non-standard CMake).
- **Integration role**: Entry point for wiring i.MX8M platform code into firmware build graph.
- **Risks**: If `lib` subtree or custom macro definitions drift, this file won’t catch it; failure appears later as missing symbols or configuration mismatch.
- **Study notes**: Use this file to locate where i.MX8M platform compilation starts, then follow `lib/` and `platform.c`.

### `sources/multimedia/sof/src/platform/imx8m/imx8m.x.in`
- **Purpose**: Xtensa linker-script template (CPP-processed) defining memory map, program headers, section placement, heaps, stack, vector tables, and firmware metadata layout for i.MX8M.
- **Important symbols/config**:
  - Includes `<sof/lib/memory.h>` and `<xtensa/config/core-isa.h>`; most addresses/sizes come from these headers.
  - `MEMORY` blocks define vector regions, IRAM text, SDRAM, heaps (`system_heap`, `runtime_heap`, etc.), stack, and metadata segments.
  - `PHDRS` maps sections to ELF load/note headers; metadata uses `PT_NOTE`.
  - `ENTRY(_ResetVector)` sets boot entry.
  - Cache attribute constants and `_memmap_cacheattr_reset` are platform-critical MMU/cache behavior settings.
  - Sections of note: `.fw_ready`, `.fw_metadata`, `.static_uuid_entries`, `.static_log_entries`, heap NOLOAD sections, and Xtensa vector sections.
- **Dependencies**: Tight coupling to Xtensa core vector addresses/macros and SOF memory-layout macros; expected by startup code, IPC metadata parsers, and loader tooling.
- **Integration role**: Central contract between compiled objects and runtime memory/boot expectations; also enables discovery of FW-ready/manifest metadata via dedicated sections.
- **Risks**:
  - Any mismatch between memory macros and real hardware/reserved regions can cause boot failure or corruption.
  - Alignment-sensitive regions (`EXT_MAN_ALIGN`, heap alignments, vector sizes) are easy to break with seemingly small changes.
  - `NOLOAD` heap/stack assumptions require correct zero/init behavior elsewhere.
- **Study notes**: Correlate `.fw_ready`/`.fw_metadata` here with platform globals in `platform.c`; validate all `*_BASE`/`*_SIZE` macros at preprocessed output level when debugging boot/link issues.

### `sources/multimedia/sof/src/platform/imx8m/platform.c`
- **Purpose**: i.MX8M platform bring-up: publishes FW-ready metadata, defines IPC window manifest data, handles boot-complete signal, and performs platform runtime initialization.
- **Important symbols/config**:
  - `ready` (`struct sof_ipc_fw_ready`) in `__section(".fw_ready")`: boot handshake payload with version/build/hash/ABI.
  - `BLD_COUNTERS` gate: reproducible-build default (`build=-1`, fixed date/time strings) vs. real build/date/time embedding.
  - `xsram_window` (`struct ext_man_windows`) in `__section(".fw_metadata")`, aligned to `EXT_MAN_ALIGN`: declares six mailbox regions (`UPBOX`, `DOWNBOX`, `DEBUG`, `TRACE`, `STREAM`, `EXCEPTION`).
  - `platform_boot_complete()`: writes `ready` to DSP mailbox then triggers MU interrupt (`imx_mu_xcr_rmw(...)`).
  - `platform_init()`: interrupt/clock init, EDF+LL schedulers, timer domain, agent init, max CPU clock, DMA init, IPC init, DAI init, optional trace DMA init, heap trace dump.
- **Dependencies**: Mailbox, MU driver, scheduler layers, clock/timer/CPU APIs, DMA/DAI subsystems, IPC stack, build/version macros, and linker sections from `imx8m.x.in`.
- **Integration role**: Runtime counterpart to linker metadata layout; provides host-visible readiness and memory-window descriptors expected by host IPC/loader.
- **Risks**:
  - TODO `flags = 0` in all window descriptors suggests incomplete capability/permission signaling.
  - `platform_init()` returns `-ENODEV` for DMA/DAI failures, so these are hard boot blockers.
  - CPU is forced to `CLK_MAX_CPU_HZ`; the lower-power transition is intentionally disabled (performance vs. power tradeoff).
- **Study notes**:
  - Check host-side parsing of `EXT_MAN_ELEM_WINDOW` and mailbox offsets for compatibility.
  - Verify `.fw_ready` and `.fw_metadata` sections are present in final ELF and correctly aligned per linker script.
  - `platform_context_save()` is currently stubbed (`return 0`), so suspend/resume behavior likely lives elsewhere or is not implemented here.

