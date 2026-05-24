# Research: sources/multimedia/sof/src/platform/amd/renoir/CMakeLists.txt

Source group: `group-025952-78d3bd85bcc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/renoir/CMakeLists.txt`

- **Purpose:** Registers Renoir platform sources into SOF build.
- **Important symbols/config:** `add_subdirectory(lib)` pulls Renoir-specific library subtree; `add_local_sources(sof platform.c)` adds `platform.c` to the `sof` target’s local source set.
- **Dependencies:** CMake helper macros/functions (`add_local_sources`) defined by higher-level SOF build system.
- **Integration role:** Entry point for Renoir platform compilation unit wiring; without this file, Renoir platform init code would not be linked.
- **Risks:** Very thin file; main risk is build breakage if `lib/` layout or macro contracts change upstream.
- **Study notes:** Good starting point to trace platform composition: inspect `renoir/lib` and parent CMake files to see what symbols are expected from this platform.

## FILE: `sources/multimedia/sof/src/platform/amd/renoir/platform.c`

- **Purpose:** Implements Renoir platform boot/runtime initialization, firmware-ready metadata publication, and boot-complete host notification path.
- **Important symbols/config:**
  - `ready` in section `.fw_ready`: IPC FW-ready structure populated with version/ABI/tag and optional debug build metadata.
  - `xsram_window` in section `.fw_metadata`: external manifest window table (`NUM_ACP_WINDOWS=6`) describing mailbox/trace/stream/exception memory regions.
  - `timer_shared`: shared timer descriptor (`TIMER0`, `IRQ_NUM_TIMER0`).
  - `platform_init(struct sof *sof)`: main init sequence (interrupts, clocks, EDF/LL schedulers, timer domain, DMA, IPC, DAI, optional DMA trace).
  - `platform_boot_complete(uint32_t)`: writes FW-ready to mailbox, triggers DSP->host interrupt via ACP registers, then lowers CPU freq to default.
  - `platform_context_save()` currently stubbed to success.
  - `platform_wait_for_interrupt()` wraps `arch_wait_for_interrupt()`.
- **Dependencies:**
  - SOF core subsystems: scheduler, mailbox, IPC, DAI, DMA, memory allocators, tracing.
  - AMD ACP-specific pieces: `acp_dma_init`, ACP interrupt trigger helpers, scratch/intr registers (`PU_REGISTER_BASE`, `ACP_SW_INTR_TRIG`).
  - Compile-time config gates: `DEBUG_BUILD`, `CONFIG_TRACE`.
- **Integration role:** This file is the Renoir platform hook layer that binds generic SOF runtime to AMD ACP hardware sequencing and advertises host-visible memory windows/firmware readiness.
- **Risks:**
  - Hardcoded constants (`sa_init(..., 200000)`, trace destination `0x03800000`, trace size `65536`) can drift from platform memory map assumptions.
  - Minimal error propagation detail (`-ENODEV` on different init failures) can obscure root cause.
  - `platform_context_save()` no-op may be insufficient for suspend/resume or low-power scenarios if required elsewhere.
  - Direct register writes in boot complete path are timing/order sensitive.
- **Study notes:** Verify alignment between `xsram_window` offsets/sizes and linker/mailbox definitions; trace init order dependencies (`platform_clock_init` before schedulers, DMA domain LL scheduler after DMA init).

## FILE: `sources/multimedia/sof/src/platform/amd/renoir/renoir.x.in`

- **Purpose:** Preprocessed linker script defining Renoir Xtensa memory layout, program headers, section placement, heaps/stacks, vector tables, and firmware metadata note regions.
- **Important symbols/config:**
  - `MEMORY` regions for vectors (`vector_*`), IRAM text, SDRAM, stack, heaps, static UUID/log note segments, and external manifest segment.
  - `PHDRS` map loadable vs note segments (`PT_LOAD`, `PT_NOTE`).
  - `ENTRY(_ResetVector)` sets reset entrypoint.
  - Cache attribute constants (`_memmap_cacheattr_*`) and provided symbols (`_memmap_vecbase_reset`).
  - `_EXT_MAN_ALIGN_ = 16` and `EXTERN(ext_man_fw_ver)` tie linker output to external manifest metadata.
  - `SECTIONS` places reset/interrupt vectors, `.text/.rodata/.data/.bss`, stack/heaps, static UUID/log entries, and `.fw_metadata`.
  - Explicit `KEEP` usage preserves critical vectors/init/fw metadata from garbage collection.
- **Dependencies:**
  - Preprocessor macros from `sof/lib/memory.h` and Xtensa core config (`xtensa/config/core-isa.h`).
  - Section names emitted by platform/runtime code (`.fw_ready`, `.fw_metadata`, `.trace_ctx`, `*.initcall`, `*.static_uuids`, `*.static_log*`).
- **Integration role:** Central contract between compiled objects and hardware memory map; it ensures runtime data structures (mailboxes, heaps, metadata) land at host/DSP-agreed addresses.
- **Risks:**
  - Memory arithmetic is fragile; small macro changes can silently cause overlap/exhaustion.
  - Formatting/consistency issues suggest maintainability hazards (`sof_stack`/`sof_sdram1` indentation, tight expressions, unusual `len` formula for `sof_iram_text_start`).
  - Multiple vector sections sharing same memory regions (debug/NMI using int4/int5 regions) rely on exact linker ordering/size assumptions.
  - Misalignment between `_EXT_MAN_ALIGN_` and producer code alignment would break metadata parsing.
- **Study notes:** Validate generated linker map for region sizes/overlaps; cross-check heap/stack symbols with runtime allocators; confirm `.fw_metadata` output matches parser expectations in host/boot firmware.

