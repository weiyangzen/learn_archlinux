# Research: sources/multimedia/sof/src/platform/amd/rembrandt/CMakeLists.txt

Source group: `group-025945-89db946ca0f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/rembrandt/CMakeLists.txt`

**Purpose**
- Registers the Rembrandt platform subtree in SOF build and adds Rembrandt platform source compilation units.

**Important symbols/configuration**
- `add_subdirectory(lib)`: pulls in platform-local library components.
- `add_local_sources(sof platform.c)`: attaches `platform.c` to the `sof` target/source set.

**Dependencies**
- CMake helper macros/functions (`add_subdirectory`, `add_local_sources`) defined by the parent SOF build system.

**Integration role**
- Minimal glue entrypoint that ensures Rembrandt-specific runtime init code is included in firmware images.

**Risks**
- Build coupling is implicit: if `lib/` or `platform.c` assumptions change, this file won’t enforce compatibility checks.

**Study notes**
- Track where `add_local_sources` is defined to understand source aggregation behavior across platforms.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/platform.c`

**Purpose**
- Implements Rembrandt platform boot/runtime initialization and boot-complete host notification path.
- Publishes firmware-ready metadata and mailbox window layout for host-side discovery.

**Important symbols/configuration**
- `ready` (`.fw_ready` section): `sof_ipc_fw_ready` payload with firmware version/ABI/tag and debug-only build/date/time fields.
- `xsram_window` (`.fw_metadata` section): extended manifest window table (`NUM_ACP_WINDOWS = 6`) for UPBOX/DOWNBOX/DEBUG/TRACE/STREAM/EXCEPTION mailbox regions.
- `platform_init(struct sof *sof)`:
  - Initializes interrupts, clocks, EDF + LL schedulers, timer domain, scheduling agent, CPU max clock, ACP DMA, DMA scheduling domain, IPC, DAI, optional DMA trace, heap trace.
- `platform_boot_complete(uint32_t boot_message)`:
  - Writes `ready` to DSP mailbox, triggers ACP DSP->host interrupt path, then restores CPU clock to default.
- `platform_context_save(struct sof *sof)` currently stubbed (`return 0`).

**Dependencies**
- SOF core subsystems: scheduler, IPC, DAI, DMA, mailbox, memory allocators, tracing.
- RTOS/platform layers: interrupt, timer domains, clock/cpu controls, ACP register access.
- ABI/manifest headers: IPC structs, ext manifest window encoding.

**Integration role**
- Main Rembrandt platform bring-up sequence used during firmware start.
- Provides host-visible ABI metadata and memory-window contract required for host-driver communication.

**Risks**
- Hardcoded values:
  - `sa_init(sof, 200000)` (comment says `CONFIG_SYSTICK_PERIOD` hardcoded).
  - Trace DMA destination `0x03800000` and size `65536`.
- Potential null/failed object handling gaps after domain init calls (`timer_domain_init`, `dma_multi_chan_domain_init`) before dereference.
- `boot_message` parameter is unused in `platform_boot_complete`.
- Clock is raised to max early and only lowered at boot complete; failure paths before boot complete may leave non-default frequency.

**Study notes**
- Verify host driver expects exactly 6 windows and these offsets/sizes for Rembrandt.
- Check ACP interrupt register semantics (`ACP_SW_INTR_TRIG`) and whether clearing `trig_dsp0_to_host_intr` post-trigger is required ordering.
- Compare with other AMD SOF platforms to confirm hardcoded trace config and systick policy.

---

## `sources/multimedia/sof/src/platform/amd/rembrandt/rembrandt.x.in`

**Purpose**
- Preprocessed GNU linker script for Rembrandt Xtensa firmware image layout.
- Defines memory regions, program headers, section placement, heap/stack boundaries, and exported linker symbols used by runtime.

**Important symbols/configuration**
- `MEMORY` map includes:
  - Xtensa reset/interrupt vector regions (`XCHAL_*`), IRAM text area, SDRAM segments, stack, heaps, UUID/log/metadata note segments.
- `PHDRS` declares load/note program headers for vectors, code/data/heaps, metadata.
- `ENTRY(_ResetVector)` as firmware entrypoint.
- Cache attribute symbols (`_memmap_cacheattr_*`) and `_memmap_vecbase_reset`.
- `_EXT_MAN_ALIGN_ = 16`, `EXTERN(ext_man_fw_ver)`.
- Key output sections:
  - Vector text/literals (`.ResetVector.*`, `.Level*InterruptVector.*`, etc.)
  - `.iram.text`, `.text`, `.rodata`, `.data`, `.bss`
  - `.fw_ready`, `.fw_metadata`, static UUID/log entries
  - NOLOAD heaps (`.system_heap`, `.runtime_heap`, `.buffer_heap`, etc.) and stack allocation block.

**Dependencies**
- Macro definitions from `sof/lib/memory.h` and Xtensa core config (`xtensa/config/core-isa.h`).
- Section names emitted by SOF sources/toolchain (`.fw_ready`, `.fw_metadata`, `.trace_ctx`, `.static_uuids`, `.static_log*`).

**Integration role**
- Governs final ELF layout consumed by loader/ROM and by host tooling reading metadata, UUID/log notes, and IPC-ready structures.
- Aligns runtime allocator regions with compile-time heap constants.

**Risks**
- Potential PHDR mapping inconsistency:
  - `.NMIExceptionVector.literal` maps to `:vector_int5_lit_phdr` instead of `vector_int7_lit_phdr`.
  - `.NMIExceptionVector.text` maps to `:vector_int5_text_phdr` instead of `vector_int7_text_phdr`.
- `sof_iram_text_start` region length expression is nontrivial (`IRAM_BASE + (...)`); correctness depends on macro semantics and is worth validating.
- Script is highly macro-coupled; header constant drift can silently break placement/overlap assumptions.

**Study notes**
- Run map-file/ELF segment inspection to verify vector-to-PHDR assignments and region bounds.
- Cross-check heap/stack symbol expectations with runtime allocator init code.
- Confirm `.fw_metadata` and `.fw_ready` placement matches host parsing expectations for Rembrandt images.

