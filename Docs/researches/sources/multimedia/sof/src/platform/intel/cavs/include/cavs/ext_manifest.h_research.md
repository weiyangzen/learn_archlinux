# Research: sources/multimedia/sof/src/platform/intel/cavs/include/cavs/ext_manifest.h

Source group: `group-026010-720361f24fc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/ext_manifest.h`

**Purpose**
Defines cAVS-specific extension-manifest payload types for platform config data in firmware manifests.

**Important symbols / configuration**
- `enum cavs_config_elem_type`
  - `EXT_MAN_CAVS_CONFIG_LPRO = 1`
  - `EXT_MAN_CAVS_CONFIG_OUTBOX_SIZE`
  - `EXT_MAN_CAVS_CONFIG_INBOX_SIZE`
  - `EXT_MAN_CAVS_CONFIG_LAST_ELEM` sentinel/end marker
- `struct ext_man_cavs_config_data`
  - Starts with `struct ext_man_elem_header hdr`
  - Followed by flexible array `struct config_elem elems[]`
  - Marked `__packed` (layout-sensitive on-wire/binary format)

**Dependencies**
- `<kernel/ext_manifest.h>` for `ext_man_elem_header`, `config_elem`, and manifest element conventions.

**Integration role**
Acts as the cAVS platform-facing schema layer for `EXT_MAN_ELEM_PLATFORM_CONFIG_DATA` manifest sections, so parser/producer code can exchange platform parameters (LPRO/inbox/outbox sizing) with fixed binary layout.

**Risks / caveats**
- Binary ABI sensitivity due to `__packed` + flexible array; any struct or enum drift can break manifest parsing.
- Enum values are protocol-relevant; reordering/changing IDs is risky.
- End-comment guard name mismatch (`__KERNEL_EXT_MANIFEST_H__` vs file’s `__CAVS_EXT_MANIFEST_H__`) is harmless at compile time but can confuse maintainers/tools.

**Study notes**
Trace where `ext_man_cavs_config_data` is serialized/deserialized and confirm `EXT_MAN_CAVS_CONFIG_*` IDs match host/loader expectations.

---

## `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/mem_window.h`

**Purpose**
Declares cAVS platform memory-window initialization API and a flag controlling zeroing behavior.

**Important symbols / configuration**
- `MEM_WND_INIT_CLEAR` = `BIT(0)`  
  Indicates memory windows should be cleared during init.
- `void platform_memory_windows_init(uint32_t flags);`  
  Platform entrypoint for window setup, parameterized by flags.

**Dependencies**
- `<rtos/bit.h>` for `BIT()`.
- `<stdint.h>` for `uint32_t`.

**Integration role**
Provides the public contract used by platform bring-up/boot paths to initialize shared memory windows (likely host-DSP communication windows).

**Risks / caveats**
- Flag semantics are minimal here; callers must pass correct bitmask or behavior may silently differ.
- Include-guard end-comment mismatch (`__CAVS_MEM_WND_H__` vs `__CAVS_MEM_WINDOW_H__`) is cosmetic but can mislead review/debug.

**Study notes**
Find implementation of `platform_memory_windows_init()` and call sites to map window lifecycle, required ordering, and whether clear is mandatory for security/stability.

---

## `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/version.h`

**Purpose**
Centralizes cAVS hardware version constants and maps build config to a single `CAVS_VERSION` macro.

**Important symbols / configuration**
- `CAVS_VERSION_2_5` = `0x20500`
- Conditional mapping:
  - `#if CONFIG_CAVS_VERSION_2_5`
  - `#define CAVS_VERSION CAVS_VERSION_2_5`
- `HW_CFG_VERSION` aliases `CAVS_VERSION`

**Dependencies**
- Relies on Kconfig/preprocessor symbol `CONFIG_CAVS_VERSION_2_5` being defined by build system.

**Integration role**
Feeds version-dependent compile-time logic via `CAVS_VERSION`/`HW_CFG_VERSION`, allowing platform code to gate hardware-specific behavior.

**Risks / caveats**
- No fallback/`#error` path if no `CONFIG_CAVS_VERSION_*` is enabled; `CAVS_VERSION` may be undefined and fail later in less-clear places.
- Currently single-version mapping suggests limited scalability unless extended with additional guarded blocks.

**Study notes**
Check all uses of `HW_CFG_VERSION`/`CAVS_VERSION` and confirm build configs always set exactly one cAVS version option.

