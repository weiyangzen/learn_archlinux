# Research: sources/multimedia/sof/src/platform/tigerlake/include/platform/platform.h

Source group: `group-026081-5b858aa492e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/tigerlake/include/platform/platform.h`

**Purpose**
- Tiger Lake platform-specific header fragment for SOF, providing core platform constants and a small set of exported symbols used by C code (non-assembler/linker paths).
- Enforces include-discipline: it must be reached via `sof/platform.h`, not included directly from external paths.

**Important symbols / configuration**
- `HOST_PAGE_SIZE 4096`: canonical host page size assumption.
- `PLATFORM_MAX_CHANNELS 8`: max audio channels supported at platform level.
- `PLATFORM_MAX_STREAMS 16`: max stream count limit.
- `DMA_TRACE_LOCAL_SIZE (HOST_PAGE_SIZE * 2)`: local DMA trace buffer sizing policy.
- `extern intptr_t _module_init_start`, `_module_init_end`: linker-defined boundaries for module init region.
- Include guards are two-level and policy-based:
- `__SOF_PLATFORM_H__` gate (must already be set by umbrella include).
- `__PLATFORM_PLATFORM_H__` standard idempotency guard.

**Dependencies**
- Standard/RTOS includes for C context:
- `<rtos/clk.h>`
- `<stddef.h>`
- `<stdint.h>`
- `<cavs/version.h>`
- Forward declarations:
- `struct ll_schedule_domain;`
- `struct timer;`
- Build-context guards:
- Excludes declarations when `__ASSEMBLER__` or `LINKER` is defined.

**Integration role**
- Acts as Tiger Lake’s platform capability/limit declaration point consumed by broader SOF platform abstraction.
- Provides shared numeric limits likely used by DMA/stream/topology/runtime allocation logic across platform modules.

**Risks / caveats**
- Hardcoded limits (`8`, `16`, `4096`) can drift from hardware/firmware reality if not kept synchronized with runtime capabilities.
- Strict inclusion policy (`#error` outside `sof/platform.h`) can break out-of-tree or ad-hoc includes.
- Linker symbol externs rely on linker script correctness; mismatch can cause init-range traversal faults.

**Study notes**
- Confirm where `_module_init_start/_end` are defined in linker scripts and how init iteration uses them.
- Trace consumers of `PLATFORM_MAX_STREAMS` and `PLATFORM_MAX_CHANNELS` to identify whether limits are compile-time-only or validated at runtime.
- Check if newer platforms override `HOST_PAGE_SIZE` assumptions or depend on 4K fixed behavior.

