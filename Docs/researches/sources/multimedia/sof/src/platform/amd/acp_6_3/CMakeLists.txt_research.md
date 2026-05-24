# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/CMakeLists.txt

Source group: `group-025925-3e9896792434`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/CMakeLists.txt`
- **Purpose:** Registers AMD ACP 6.3 platform sources in SOF build.
- **Important symbols/configuration:** `add_subdirectory(lib)` pulls platform-local support code; `add_local_sources(sof platform.c)` adds `platform.c` to the `sof` target.
- **Dependencies:** Relies on SOF CMake helper macros and a sibling `lib/` directory being present.
- **Integration role:** Entry point for this platform folder into the global firmware build graph.
- **Risks:** Minimal logic here; breakage is mostly structural (missing `lib/` dir, renamed `platform.c`, or macro contract changes).
- **Study notes:** Check `lib/CMakeLists.txt` next to understand which low-level ACP objects are linked alongside `platform.c`.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/acp_6_3.x.in`
- **Purpose:** Xtensa linker script template for ACP 6.3 firmware image layout (vectors, code/data, heaps, stack, metadata).
- **Important symbols/configuration:** Defines `MEMORY` regions from Xtensa vector addresses and SOF memory macros (`SOF_MEM_*`, `DRAM*`, `SRAM1_BASE`, heap bases/sizes); sets `ENTRY(_ResetVector)`; exports cache attribute presets (`_memmap_cacheattr_*`); places `.fw_ready` and `.fw_metadata`; emits PT_LOAD/PT_NOTE segments via `PHDRS`.
- **Dependencies:** Preprocessed with GNU CPP; depends on `<sof/lib/memory.h>` and `<xtensa/config/core-isa.h>` for address/size constants; coordinated with C sections in platform code (notably `.fw_ready`, `.fw_metadata`, static UUID/log notes).
- **Integration role:** Governs final ELF memory map and program headers consumed by boot/runtime tooling and host-side metadata readers.
- **Risks:**  
  - `NMIExceptionVector` sections are mapped to `vector_int5_*_phdr` instead of `vector_int7_*_phdr`, which looks inconsistent and may be intentional legacy or a mapping defect.  
  - Layout is tightly coupled to macro values; wrong base/size constants can silently overlap vectors/heaps/stack.  
  - Metadata and mailbox contracts depend on exact section placement/alignment (`ALIGN(1024)`, `_EXT_MAN_ALIGN_`).
- **Study notes:** Verify this script against adjacent AMD ACP platform linker scripts to confirm whether the NMI PHDR mapping and IRAM length expression are deliberate.

## `sources/multimedia/sof/src/platform/amd/acp_6_3/platform.c`
- **Purpose:** ACP 6.3 platform bring-up and boot-notification path for SOF firmware.
- **Important symbols/configuration:**  
  - `ready` (`.fw_ready` section): firmware-ready IPC payload with version/build metadata.  
  - `xsram_window` (aligned ext manifest window table, optionally in `.fw_metadata`): declares 6 IPC/mailbox regions (`UPBOX`, `DOWNBOX`, `DEBUG`, `TRACE`, `STREAM`, `EXCEPTION`).  
  - `timer` (`TIMER0`, `IRQ_NUM_TIMER0`): shared platform/system timer object.  
  - `platform_init()`: interrupt/clock/scheduler init, timer domains, SA init, CPU clock boost, ACP DMA init, DMA scheduling domain, IPC/DAI init, optional trace DMA setup.  
  - `platform_boot_complete()`: writes `ready` (and window table in binary build), signals host via scratch + software interrupt, then lowers CPU clock.
- **Dependencies:** SOF core subsystems (interrupt, clocks, scheduler, DMA, IPC, DAI, mailbox, heaps, trace) and ACP-specific register/offset headers (`chip_offset_byte.h`, ACP IRQ/register helpers).
- **Integration role:** Main platform lifecycle hooks (`platform_init`, `platform_boot_complete`, context-save stub, WFI wrapper) used by common SOF runtime.
- **Risks:**  
  - `platform_boot_complete()` uses MMIO writes/interrupt trigger ordering; host handshake is timing-sensitive.  
  - Trace DMA setup hardcodes destination `0x03800000` and size `65536`; mismatch with memory map can corrupt memory.  
  - Error handling returns `-ENODEV` for both DMA and DAI init failures, reducing diagnosability.
- **Study notes:** Cross-check mailbox offsets/sizes with platform memory headers and host driver expectations; inspect ACP DMA init path for channel count/clock assumptions used by `dma_multi_chan_domain_init()`.

