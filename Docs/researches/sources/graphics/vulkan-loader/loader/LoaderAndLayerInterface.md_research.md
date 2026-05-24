# Research: sources/graphics/vulkan-loader/loader/LoaderAndLayerInterface.md

Source group: `group-021914-13e6ae56acb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/loader/CMakeLists.txt`
- **Purpose:** Platform-aware build orchestration for the Vulkan loader shared/static library, optional framework, and packaging artifacts.
- **Important symbols/config:** `loader_specific_options`, `NORMAL_LOADER_SRCS`, `OPT_LOADER_SRCS`, `UNKNOWN_FUNCTIONS_SUPPORTED`, `USE_MASM`, `USE_GAS`, `APPLE_STATIC_LOADER`, sanitizer options, `LOADER_USE_UNSAFE_FILE_SEARCH`.
- **Dependencies:** `Vulkan::Headers`, `Threads`, `Python3` (for cross-compile ASM define extraction), `PkgConfig`, platform link libs (`cfgmgr32`, `CoreFoundation`, `dl`, `m`).
- **Integration role:** Central build switchboard selecting platform sources, assembler paths, generated `gen_defines.asm`, install/export metadata (`Vulkan::Loader`, `vulkan.pc`, CMake config exports).
- **Risks:** Many conditional branches (OS/arch/compiler/cross) can drift; assembler probe logic is fragile; known `.pc` install-prefix caveat documented in file.
- **Study notes:** Track `UNKNOWN_FUNCTIONS_SUPPORTED` path end-to-end (ASM tests -> `asm_offset` -> `gen_defines.asm` -> unknown function trampolines).

## `sources/graphics/vulkan-loader/loader/LoaderAndLayerInterface.md`
- **Purpose:** Redirect notice; document moved.
- **Important symbols/config:** Pointer to `../docs/LoaderInterfaceArchitecture.md`.
- **Dependencies:** None (doc-only).
- **Integration role:** Prevents stale architecture doc usage.
- **Risks:** Minimal; risk is readers missing canonical doc if this file is read in isolation.
- **Study notes:** Use top-level `docs/LoaderInterfaceArchitecture.md` for actual architecture.

## `sources/graphics/vulkan-loader/loader/README.md`
- **Purpose:** Minimal local entrypoint to loader architecture doc and build doc.
- **Important symbols/config:** References `../docs/LoaderInterfaceArchitecture.md` and top-level `BUILD.md`.
- **Dependencies:** None (doc-only).
- **Integration role:** Lightweight orientation for this subdirectory.
- **Risks:** Sparse guidance; relies on external docs.
- **Study notes:** Treat as pointer, not spec.

## `sources/graphics/vulkan-loader/loader/adapters.h`
- **Purpose:** Windows adapter-query ABI structs/function pointer typedefs used for adapter/registry querying.
- **Important symbols/config:** `LoaderEnumAdapters2`, `PFN_LoaderEnumAdapters2`, `LoaderQueryAdapterInfo`, `PFN_LoaderQueryAdapterInfo`, `LoaderQueryRegistryInfo`, registry enums/flags.
- **Dependencies:** Windows types (`ULONG`, `LUID`, `NTSTATUS`, `MAX_PATH`, etc.).
- **Integration role:** Declares interfaces for querying GPU adapter metadata likely needed in Windows loader-device discovery.
- **Risks:** ABI/layout sensitivity; bitfield and flexible-union payload usage can break if packing assumptions change.
- **Study notes:** Verify call-site ownership/size contracts for `private_data` and `output_*` union members.

## `sources/graphics/vulkan-loader/loader/allocation.c`
- **Purpose:** Loader allocation abstraction over Vulkan alloc callbacks with system fallback.
- **Important symbols/config:** `loader_alloc/calloc/free/realloc`, instance/device wrappers, `*_with_instance_fallback`, `DEBUG_DISABLE_APP_ALLOCATORS`.
- **Dependencies:** `allocation.h`, `VkAllocationCallbacks`, loader instance/device structs.
- **Integration role:** Shared allocator plumbing used across loader subsystems and embedded cJSON.
- **Risks:** `loader_realloc` zero-fill path uses `memset` after `realloc` without null check, so OOM can dereference null.
- **Study notes:** Allocation scope usage is consistent; callback paths align to `sizeof(uint64_t)`.

## `sources/graphics/vulkan-loader/loader/allocation.h`
- **Purpose:** Public allocation API for loader internals.
- **Important symbols/config:** `loader_aligned_size(x)` macro; instance/device alloc wrappers; generic alloc/free/realloc APIs.
- **Dependencies:** `loader_common.h` for core types.
- **Integration role:** Header contract for memory behavior across modules.
- **Risks:** Callers must pass valid `orig_size` to realloc helpers for zero-fill correctness.
- **Study notes:** Distinguish direct allocator APIs from instance-fallback variants.

## `sources/graphics/vulkan-loader/loader/asm_offset.c`
- **Purpose:** Generates `gen_defines.asm` constants describing struct offsets/sizes for assembly trampolines.
- **Important symbols/config:** `enum Assembler {MASM,MARMASM,GAS}`, `ValueInfo[]` keys like `FUNCTION_OFFSET_INSTANCE`, `EXT_OFFSET_DEVICE_DISPATCH`.
- **Dependencies:** `loader_common.h`, `log.h`, compiler-specific ASM emission behavior.
- **Integration role:** Bridge between C struct layouts and assembly unknown-function handlers.
- **Risks:** Struct layout drift can silently break ASM if generation/parsing pipeline fails; compiler-format assumptions are platform-specific.
- **Study notes:** Cross-compile mode relies on parsing emitted assembly metadata rather than executing tool.

## `sources/graphics/vulkan-loader/loader/asm_test_aarch32.S`
- **Purpose:** Probe file to test assembler support for AArch32 and `.set`/addressing syntax.
- **Important symbols/config:** `PHYS_DEV_OFFSET_INST_DISPATCH`, `PTR_SIZE`, sample `mov`/`ldr` sequence.
- **Dependencies:** GAS-style assembler.
- **Integration role:** Build-time `try_compile`/`execute_process` capability check.
- **Risks:** Synthetic test may pass while real unknown-function ASM still fails on edge toolchains.
- **Study notes:** Not runtime code; capability sentinel only.

## `sources/graphics/vulkan-loader/loader/asm_test_aarch64.S`
- **Purpose:** Probe file for AArch64 assembler support.
- **Important symbols/config:** Same constants as above, AArch64 registers/instructions.
- **Dependencies:** GAS or compatible assembler.
- **Integration role:** Enables `unknown_ext_chain_gas_aarch.S` inclusion when successful.
- **Risks:** Limited instruction coverage in test.
- **Study notes:** Used only during build detection.

## `sources/graphics/vulkan-loader/loader/asm_test_x86.S`
- **Purpose:** Probe file for x86/x86_64 GAS support in Intel syntax.
- **Important symbols/config:** `.intel_syntax noprefix`, sample indexed load using compile-time constants.
- **Dependencies:** GAS with Intel syntax support.
- **Integration role:** Gate for `unknown_ext_chain_gas_x86.S`.
- **Risks:** Narrow test; CET or platform flags might still affect real files.
- **Study notes:** Pair with CMake CET header detection path.

## `sources/graphics/vulkan-loader/loader/cJSON.c`
- **Purpose:** Loader-integrated fork of cJSON parser/printer using Vulkan-aware allocation hooks.
- **Important symbols/config:** `loader_cJSON_*` APIs, `parse_buffer`, `printbuffer`, `CJSON_NESTING_LIMIT`, version guard `1.7.18`, loader-specific backslash behavior in string printing.
- **Dependencies:** `cJSON.h`, `allocation.h`, libc (`strtod`, `snprintf`, locale).
- **Integration role:** Parses manifests/settings JSON throughout loader with custom memory management.
- **Risks:** Large parser surface; recursive parse depth; object comparison is O(n²); modified escaping behavior may diverge from strict JSON expectations.
- **Study notes:** Error pointer globals are partly disabled/commented; out-of-memory propagation uses explicit `bool *out_of_memory`.

## `sources/graphics/vulkan-loader/loader/cJSON.h`
- **Purpose:** Public header for embedded cJSON fork with loader-prefixed APIs.
- **Important symbols/config:** `cJSON` struct includes `pAllocator`; export visibility macros; type flags; parse/print/query API declarations.
- **Dependencies:** Vulkan core headers and platform export macros.
- **Integration role:** Shared contract between JSON users and `cJSON.c`.
- **Risks:** API includes mutable struct fields; caller misuse can corrupt linked-node graph.
- **Study notes:** Comments still include some upstream phrasing; use loader-prefixed names in this repo.

## `sources/graphics/vulkan-loader/loader/debug_utils.c`
- **Purpose:** Implements loader-side handling for `VK_EXT_debug_utils` and `VK_EXT_debug_report`, including trampoline/terminator paths and callback fan-out.
- **Important symbols/config:** `util_Create/Destroy*`, `terminator_*`, `debug_extensions_InstanceGpa`, conversion helpers between report/debug_utils flags/object types.
- **Dependencies:** `loader.h`, `allocation.h`, `log.h`, global `loader_lock`, ICD dispatch tables.
- **Integration role:** Ensures callbacks are managed consistently across layers/ICDs and exposes GPA-resolved extension commands.
- **Risks:** Complex lifetime/index bookkeeping across multiple ICDs; lock usage correctness is critical; error rollback paths are dense.
- **Study notes:** Terminators intentionally synthesize callbacks to avoid duplicate per-ICD message delivery.

## `sources/graphics/vulkan-loader/loader/debug_utils.h`
- **Purpose:** Declarations for debug-utils/report support and conversion utilities.
- **Important symbols/config:** `terminator_*` and `util_*` function prototypes; extension-list helpers.
- **Dependencies:** `loader_common.h`.
- **Integration role:** Shared interface used by GPA and core loader paths.
- **Risks:** Header/API drift against `debug_utils.c` can break extension dispatch wiring.
- **Study notes:** Good map of which debug entrypoints are loader-owned.

## `sources/graphics/vulkan-loader/loader/dev_ext_trampoline.c`
- **Purpose:** Declares many generic device-extension trampoline stubs (`vkdev_ext0..249`) and index-to-function resolver.
- **Important symbols/config:** `MODIFY_UNKNOWN_FUNCTION_DECLS`, `ASM_NAME`, `loader_get_dev_ext_trampoline(index)`.
- **Dependencies:** Vulkan core types; paired assembly unknown-function chain implementation.
- **Integration role:** Supports dispatch of unknown device extension functions through indexed trampolines.
- **Risks:** Hard cap of 250 entries; manual repetition risks mismatch with generators/ASM expectations.
- **Study notes:** GCC `optimize(3)` hint is for tail-call behavior; macOS symbol-name handling is explicitly addressed.

## `sources/graphics/vulkan-loader/loader/dirent_on_windows.c`
- **Purpose:** Win32 implementation of POSIX-like directory APIs for loader manifest scanning.
- **Important symbols/config:** `opendir/closedir/readdir/rewinddir` with `VkAllocationCallbacks`.
- **Dependencies:** `_findfirst/_findnext`, `allocation.h`, `errno`.
- **Integration role:** Cross-platform abstraction so loader code can use dir traversal on Windows similarly to POSIX.
- **Risks:** `errno` mapping is coarse; wildcard/path normalization edge cases depend on caller input.
- **Study notes:** Allocation path is loader-aware, preserving app allocator behavior.

## `sources/graphics/vulkan-loader/loader/dirent_on_windows.h`
- **Purpose:** Header for Windows `dirent` shim.
- **Important symbols/config:** `DIR` opaque type, `struct dirent { char *d_name; }`, API prototypes.
- **Dependencies:** Vulkan header for allocation callback type.
- **Integration role:** Interface consumed by Windows-specific loader filesystem code.
- **Risks:** Minimal `dirent` struct differs from full POSIX fields.
- **Study notes:** API intentionally extended with allocator parameter.

## `sources/graphics/vulkan-loader/loader/dlopen_fuchsia.c`
- **Purpose:** Fuchsia-specific dynamic loading helper with loader-service fallback.
- **Important symbols/config:** `dlopen_fuchsia(name, mode, driver)`, `dlerror_fuchsia`, `connect_to_vulkan_loader_svc`, `once_flag`.
- **Dependencies:** Fuchsia FIDL loader service, Zircon handles/VMO, `dlopen_vmo`.
- **Integration role:** Allows layer/driver loading when not present in process namespace.
- **Risks:** Global static error buffer and service handle; fixed error message buffer length; service connection failures propagate via custom error string.
- **Study notes:** Non-driver requests first try normal `dlopen`, then service.

## `sources/graphics/vulkan-loader/loader/dlopen_fuchsia.h`
- **Purpose:** Public declarations for Fuchsia dynamic loading helpers.
- **Important symbols/config:** `dlopen_fuchsia`, `dlerror_fuchsia`.
- **Dependencies:** Zircon C declarations, `stdbool.h`.
- **Integration role:** Header bridge for Fuchsia loader platform code.
- **Risks:** Platform-specific APIs; callers must respect `driver` semantic.
- **Study notes:** Simple wrapper header.

## `sources/graphics/vulkan-loader/loader/extension_manual.c`
- **Purpose:** Handwritten trampoline/terminator implementations for extension commands that cannot be fully auto-generated.
- **Important symbols/config:** Functions for NV external memory, EXT display surface counter/direct mode/xlib/win32 present modes/tooling info; explicit emulation/fallback logic.
- **Dependencies:** `loader.h`, `allocation.h`, `wsi.h`, ICD dispatch tables, platform extension macros.
- **Integration role:** Fills gaps in extension dispatch pipeline with validation, unwrapping, emulation, and fallback behavior.
- **Risks:** Uses `abort()` for invalid-handle/unsupported invariants; extension-support probing may be expensive (enumerating device extensions).
- **Study notes:** Good reference for loader policy when ICD lacks optional extension commands.

## `sources/graphics/vulkan-loader/loader/extension_manual.h`
- **Purpose:** Prototypes for manually maintained extension entrypoints.
- **Important symbols/config:** Trampoline/terminator declarations, platform-guarded blocks.
- **Dependencies:** Vulkan headers and platform types (`Display`, `RROutput` under guards).
- **Integration role:** Export contract for manual extension implementations.
- **Risks:** Signature drift risk if Vulkan spec changes and this header lags.
- **Study notes:** Mirrors `extension_manual.c` command surface.

## `sources/graphics/vulkan-loader/loader/gpa_helper.c`
- **Purpose:** Name-based function pointer resolver for loader trampolines/global entrypoints.
- **Important symbols/config:** `trampoline_get_proc_addr`, `globalGetProcAddr`, exhaustive `strcmp` chains for core 1.0–1.4 and extension hooks.
- **Dependencies:** `debug_utils.h`, `unknown_function_handling.h`, `wsi.h`, loader core entrypoints.
- **Integration role:** Central piece of `vkGet*ProcAddr` behavior in loader.
- **Risks:** Long manual string chain is maintenance-heavy and easy to desync from supported API list.
- **Study notes:** Resolution order matters: core -> debug/wsi/manual ext -> unknown physical-device ext -> unknown device ext.

## `sources/graphics/vulkan-loader/loader/gpa_helper.h`
- **Purpose:** Header for GPA helper functions.
- **Important symbols/config:** `trampoline_get_proc_addr`, `globalGetProcAddr`.
- **Dependencies:** `loader_common.h`.
- **Integration role:** Used by loader core when serving proc-address queries.
- **Risks:** Minimal; mostly declaration sync risk.
- **Study notes:** Keep aligned with resolver logic in `.c`.

## `sources/graphics/vulkan-loader/loader/loader.h`
- **Purpose:** Core internal loader header exposing inline handle/dispatch helpers and a broad set of loader subsystem APIs.
- **Important symbols/config:** `loader_unwrap_physical_device`, `loader_get_dispatch`, `loader_get_instance`, object/list management, layer/ICD scan and chain-creation APIs, version helpers.
- **Dependencies:** `loader_common.h`, `cJSON.h`, platform once/mutex abstractions.
- **Integration role:** Primary internal contract across nearly all loader compilation units.
- **Risks:** Very wide surface area; invariant violations (magic numbers, ownership contracts) can corrupt dispatch/lifecycle state.
- **Study notes:** Inline magic checks (`PHYS_TRAMP_MAGIC_NUMBER`, `DEVICE_DISP_TABLE_MAGIC_NUMBER`) are key defensive gates.

## `sources/graphics/vulkan-loader/loader/loader.rc`
- **Purpose:** Windows resource metadata for Vulkan loader DLL version/info.
- **Important symbols/config:** `VER_FILE_VERSION`, `VER_FILE_DESCRIPTION_STR`, `VER_FILE_VERSION_STR`, `VER_COPYRIGHT_STR`, `VS_VERSION_INFO`.
- **Dependencies:** `winres.h`; optionally regenerated from `loader.rc.in` via CMake.
- **Integration role:** Embeds product/version info in Windows binaries.
- **Risks:** Static checked-in values can become stale if not regenerated by build config.
- **Study notes:** CMake supports overriding this file when `BUILD_DLL_VERSIONINFO` is set.

