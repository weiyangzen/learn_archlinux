# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/CMakeLists.txt

Source group: `group-025932-e42ea91e0974`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/CMakeLists.txt`
- **Purpose:** Minimal platform build entry for AMD ACP 7.0 in SOF.
- **Important symbols/config:** `add_subdirectory(lib)` pulls platform-local library sources; `add_local_sources(sof platform.c)` registers `platform.c` into the `sof` target.
- **Dependencies:** Relies on SOF’s CMake helper macros (`add_local_sources`) and expected `lib/` subtree structure.
- **Integration role:** This file is the hook that makes ACP 7.0 platform code participate in the global firmware build graph.
- **Risks:** Very thin wrapper; breakage mainly comes from missing/renamed `lib` directory or `platform.c`.
- **Study notes:** Trace where `add_local_sources()` is defined to understand target scoping and compile flags inherited by this platform.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/acp_7_0.x.in`
- **Purpose:** Preprocessed Xtensa linker script for ACP 7.0 firmware image layout, vectors, heaps, stack, and metadata notes.
- **Important symbols/config:**  
  - `OUTPUT_ARCH(xtensa)`, `ENTRY(_ResetVector)`.  
  - `MEMORY` regions for reset/interrupt vectors, IRAM/DRAM/SRAM, dedicated heaps (`system_heap`, `runtime_heap`, `buffer_heap`), stack (`sof_stack`), and metadata segments (`static_uuid_entries_seg`, `static_log_entries_seg`, `fw_metadata_seg`).  
  - `PHDRS` map sections to `PT_LOAD`/`PT_NOTE`.  
  - Cache attribute symbols (`_memmap_cacheattr_*`) and `_memmap_region_map`.  
  - `SECTIONS` places vector handlers, `.text/.rodata/.data/.bss`, stack/heap NOLOAD regions, static UUID/log entries, and `.fw_metadata`.
- **Dependencies:** Macro values from `sof/lib/memory.h` and Xtensa core constants from `xtensa/config/core-isa.h`; ABI/manifest expectations from SOF loaders/tools.
- **Integration role:** Defines final ELF memory contract consumed by boot/runtime code and host-side firmware parsers (mailbox windows/metadata notes).
- **Risks:**  
  - `.NMIExceptionVector.*` sections are assigned to `vector_int5_*_phdr` instead of `vector_int7_*_phdr` (likely copy/paste mismatch).  
  - Region size expression for `sof_iram_text_start` (`IRAM_BASE + (...)`) looks unusual and should be validated against intended IRAM length math.  
  - Any drift between macro-defined region sizes and section growth can silently cause overlaps/truncation at link time.
- **Study notes:** Verify linker map output for vector/heap boundaries, and cross-check manifest/PT_NOTE consumers to ensure metadata alignment (`_EXT_MAN_ALIGN_ = 16`) matches parser expectations.

### `sources/multimedia/sof/src/platform/amd/acp_7_0/platform.c`
- **Purpose:** ACP 7.0 platform bring-up and boot handshake implementation.
- **Important symbols/config:**  
  - `ready` (`struct sof_ipc_fw_ready`) in `.fw_ready` section advertises FW version/ABI and flags.  
  - `NUM_ACP_WINDOWS` and `xsram_window` (`struct ext_man_windows`) define six IPC mailbox regions; placement differs with `CONFIG_AMD_BINARY_BUILD` (`.fw_metadata` vs aligned unused object).  
  - `platform_init()` initializes interrupts, clocks, EDF/LL scheduling domains, system agent (`sa_init(..., 200000)`), DMA, IPC, DAI.  
  - `platform_boot_complete()` writes FW_READY/mailbox windows, updates scratch register, triggers host interrupt, toggles ACP SW interrupt bit, restores default CPU clock.  
  - `platform_context_save()` is currently a stub returning `0`.
- **Dependencies:** SOF subsystems (scheduler, DMA, DAI, IPC, mailbox, clock), Zephyr logging/scheduler domain APIs, and ACP register/type definitions (`acp_sw_intr_trig_t`, `acp_scratch_mem_config_t`, register base macros).
- **Integration role:** Central platform glue between generic SOF boot flow and ACP-specific host signaling/register protocol.
- **Risks:**  
  - Hardcoded `sa_init(..., 200000)` duplicates/commented config intent and may drift from actual `CONFIG_SYSTICK_PERIOD`.  
  - `platform_boot_complete()` has no explicit failure checks around mailbox/register operations.  
  - Interrupt trigger is set then immediately written with `INTERRUPT_DISABLE`; correctness depends on hardware edge/latched semantics.  
  - Context save path is unimplemented, which may matter for low-power/resume flows.
- **Study notes:** Confirm call ordering against common SOF boot path, inspect ACP interrupt register semantics, and verify host expects `xsram_window` in mailbox only for `CONFIG_AMD_BINARY_BUILD`.

