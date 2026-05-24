# Research: sources/multimedia/sof/src/include/sof/fw-ready-metadata.h

Source group: `group-025865-ad06e6e46e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/auth_api_iface.h`
- **Purpose**: Defines a versioned authentication interface contract for verifying signed firmware/library images (chunked async flow supported).
- **Important symbols/config**:
  - Version macros: `AUTH_API_VERSION_MAJOR/MINOR/PATCH` (`2.0.0`).
  - Scratch requirements: `AUTH_SCRATCH_BUFF_SZ` (`0xA000`, 40KB), must be in L2 local memory and aligned to SHA constraints.
  - Enums: `auth_phase` (`FIRST/MID/LAST`), `auth_result`, `auth_image_type` (`ROM_EXT/MAIN_FW/LIB`).
  - Function tables: `struct auth_api_version`, `struct auth_api` (init, async start, busy, result, logger registration).
  - Context carrier: `struct auth_api_ctx`.
- **Dependencies**: `auth/intel_status_logger_iface.h`, std integer/size headers; consumers must provide concrete implementation behind function pointers.
- **Integration role**: Used by loaders (e.g., library manager) to authenticate manifests/images before activation.
- **Risks**:
  - Misaligned or wrong-location scratch buffer can hard-fail auth init.
  - Async flow misuse (`phase` ordering, polling `busy/result`) can produce false negatives.
  - Return-code set is documented in comments only; callers must map platform error enums correctly.
- **Study notes**: Find implementation of `struct auth_api` provider to confirm lifecycle guarantees and thread/core safety.

---

### `sources/multimedia/sof/src/include/sof/boot_test.h`
- **Purpose**: Lightweight boot-time test hooks/macros with optional one-shot execution.
- **Important symbols/config**:
  - `CONFIG_SOF_BOOT_TEST` gates `TEST_RUN_ONCE(fn, ...)`.
  - `TEST_CHECK_RET(ret, testname)` logs and reports pass/fail via `ztest_test_fail/pass`.
  - `sof_run_boot_tests()` entrypoint.
- **Dependencies**: Zephyr logging when `!CONFIG_LIBRARY`; ztest symbols expected by macro usage context.
- **Integration role**: Enables self-tests during boot without permanent runtime overhead when disabled.
- **Risks**:
  - `TEST_CHECK_RET` assumes ztest API availability; misuse outside test-enabled builds may break.
  - One-shot static flag is function-local, not resettable in-process.
- **Study notes**: Trace where `sof_run_boot_tests()` is called in boot sequence and which tests are conditionally compiled.

---

### `sources/multimedia/sof/src/include/sof/coherent.h`
- **Purpose**: Shared-memory ownership API for coherent/incoherent multi-core platforms, with cache maintenance and locking.
- **Important symbols/config**:
  - `struct coherent` header must be embedded at object start; cache-line aligned via `__coherent`.
  - Dual API paths by `CONFIG_INCOHERENT` and `__ZEPHYR__`: spinlock/atomic vs mutex/thread variants.
  - Core operations/macros: `coherent_init`, `coherent_shared`, `coherent_acquire`, `coherent_release`, `coherent_free` (+ thread aliases).
  - Debug checks: alias/core verification macros (`COHERENT_CHECK_ALIAS`, `COHERENT_CHECK_NONSHARED_CORES`).
- **Dependencies**: spinlocks/mutexes, cache helpers (`dcache_*`, cached/uncached alias conversion), allocator (`rzalloc/rfree`), CPU ID.
- **Integration role**: Core infra for safe shared object access across CPUs where hardware coherence is partial/absent.
- **Risks**:
  - Header itself contains a `FIXME` acknowledging potential cache-invalidating correctness issue in acquire path.
  - Strict API discipline required; direct access outside acquire/release can corrupt data.
  - Wrong atomic/sleep-context API choice can assert/panic.
- **Study notes**: Prioritize auditing callers for correct alias/context usage and verify if FIXME is resolved elsewhere.

---

### `sources/multimedia/sof/src/include/sof/common.h`
- **Purpose**: Foundational portability/utility macros (alignment, assertions, config tests, container helpers, HiFi capability selection).
- **Important symbols/config**:
  - Alignment: `ALIGN_UP`, `ALIGN_DOWN`, `ALIGN`, with optional runtime panic verification (`VERIFY_ALIGN`).
  - Compile-time/runtime helpers: `STATIC_ASSERT`, `IS_ENABLED`, `ARRAY_SIZE`, `container_of`, `attr_container_of`.
  - DSP capability selection: `SOF_USE_HIFI`, `SOF_USE_MIN_HIFI`, `SOF_MAX_XCHAL_HIFI`, `SOF_FRAME_BYTE_ALIGN`.
  - Safety hint: `ASSUME_ALIGNED`.
- **Dependencies**: toolchain/compiler defines (`__XCC__`, `__clang__`, `__XTENSA__`, `__ZEPHYR__`), panic/trace headers in xtensa path.
- **Integration role**: Included pervasively; centralizes low-level behavior and build-time feature expression.
- **Risks**:
  - Macro-heavy behavior changes by compiler/toolchain; subtle differences in diagnostics/runtime checks.
  - Misuse of alignment macros with non-power-of-two values can panic in verify-enabled builds.
- **Study notes**: When debugging platform-specific behavior, check preprocessor branch selected here first.

---

### `sources/multimedia/sof/src/include/sof/fw-ready-metadata.h`
- **Purpose**: Thin compatibility/include wrapper for firmware-ready metadata definitions.
- **Important symbols/config**: No local types; re-exports from `<ipc/info.h>`.
- **Dependencies**: `ipc/info.h`.
- **Integration role**: Stable include point for users expecting `fw-ready-metadata` naming.
- **Risks**: Low; mostly include indirection.
- **Study notes**: Actual metadata schema lives in `ipc/info.h`.

---

### `sources/multimedia/sof/src/include/sof/lib_manager.h`
- **Purpose**: Public interface and core structures for dynamic library/module loading management (IPC4-centric).
- **Important symbols/config**:
  - Limits/ID packing: `LIB_MANAGER_MAX_LIBS`, `LIB_MANAGER_LIB_ID_SHIFT`, module/lib ID pack/unpack macros.
  - `CONFIG_LIBRARY_MANAGER`-gated internals: `ext_library`, per-library/module descriptors, segments, notification pool.
  - Optional auth integration via `CONFIG_LIBRARY_AUTH_SUPPORT` (`auth_api_iface.h`).
  - Key APIs: `lib_manager_init`, `lib_manager_load_library`, `lib_manager_register_module`, manifest accessors, BSS address helper, notification msg lifecycle.
- **Dependencies**: SOF list/component infra, rimage manifests, IPC messaging, optional auth API, Zephyr LLEXT objects (forward-declared).
- **Integration role**: Bridges IPC load commands to DMA transfer, validation/auth, placement, and driver registration.
- **Risks**:
  - ID bit-packing errors can misroute module lookups.
  - Complex state around prepare/load IPC phases (`runtime_data`) can leak or desync.
  - Notification pool reuse/cleanup correctness affects IPC resource stability.
- **Study notes**: Map header APIs to implementation path handling `SOF_IPC4_GLB_LOAD_LIBRARY_PREPARE` vs `LOAD_LIBRARY`.

---

### `sources/multimedia/sof/src/include/sof/list.h`
- **Purpose**: Minimal intrusive doubly-linked list utility.
- **Important symbols/config**:
  - Core type: `struct list_item { next, prev }`.
  - Ops: `list_init`, prepend/append/delete, emptiness/last checks, iterators (forward/reverse/safe).
  - Container extraction macros: `list_item`, `list_first_item`, `list_next_item`.
  - `list_relink()` supports head-address relocation.
- **Dependencies**: `offsetof` availability from includer context.
- **Integration role**: Fundamental container primitive used across subsystems.
- **Risks**:
  - No internal corruption guards; caller must enforce invariants and synchronization.
  - `list_relink` is specialized; misuse after partial moves can leave dangling head references.
- **Study notes**: Audit list users for deletion during iteration (must use `list_for_item_safe`).

---

### `sources/multimedia/sof/src/include/sof/llext_manager.h`
- **Purpose**: API facade for Zephyr loadable extension (LLEXT) module lifecycle and memory-domain integration.
- **Important symbols/config**:
  - `CONFIG_LLEXT` gates real APIs; otherwise no-op macros return success/fallback values.
  - `module_is_llext()` checks manifest `load_type` (`LLEXT`/`LLEXT_AUX`).
  - Lifecycle/domain APIs: allocate/free module, add library, add/remove mem domain, `comp_is_llext`.
  - Experimental DRAM store/restore gated by `CONFIG_LLEXT_EXPERIMENTAL && !CONFIG_ADSP_IMR_CONTEXT_SAVE`.
- **Dependencies**: manifest types, component types, Zephyr memory domain.
- **Integration role**: Abstraction boundary letting generic code call LLEXT operations even when feature-disabled.
- **Risks**:
  - Stubbed no-op macros can hide missing feature wiring in builds where callers expect real behavior.
  - Restore path returns `-ENOSYS` by macro in non-experimental configs; callers must handle.
- **Study notes**: Check call sites for feature guards vs blind calls expecting non-zero work.

---

### `sources/multimedia/sof/src/include/sof/objpool.h`
- **Purpose**: Object-pool allocator interface with reuse semantics and growth policy.
- **Important symbols/config**:
  - `struct objpool_head` tracks pool list + backing region/heap/flags.
  - APIs: `objpool_alloc`, `objpool_free`, `objpool_prune`, `objpool_iterate`.
  - Growth behavior documented: block batches 2,4,8,16,32, then fixed 32; allocated blocks are not individually freed.
- **Dependencies**: list API, region/heap forward declarations.
- **Integration role**: Reduces alloc/free churn for repeated object lifecycles in Zephyr SOF paths.
- **Risks**:
  - Memory retention by design can look like leak under bursty workloads.
  - First allocation size becomes contract for that pool head; mixed sizes are invalid usage.
- **Study notes**: Validate implementation enforces size consistency and handles iterator termination semantics robustly.

---

### `sources/multimedia/sof/src/include/sof/platform.h`
- **Purpose**: Platform abstraction entrypoints required by core firmware lifecycle.
- **Important symbols/config**:
  - `platform_boot_complete(boot_message)`
  - `platform_init(struct sof *)`
  - `platform_context_save(struct sof *)`
- **Dependencies**: pulls platform-specific `<platform/platform.h>`; core `struct sof`.
- **Integration role**: Defines mandatory hooks every platform port must implement.
- **Risks**: Contract-only header; behavior depends entirely on per-platform implementation correctness.
- **Study notes**: Review target platform implementations for error propagation and suspend/resume completeness.

---

### `sources/multimedia/sof/src/include/sof/tlv.h`
- **Purpose**: TLV data structure and helper inlines for serializing/parsing variable metadata blocks.
- **Important symbols/config**:
  - Types: `struct sof_tlv`, `struct sof_tl`.
  - Helpers: `tlv_next`, `tlv_value_uint32_set`, `tlv_value_set`, `tlv_value_get`, `tlv_value_ptr_get`.
  - Packing/alignment: `__packed __aligned(4)`.
- **Dependencies**: `memcpy_s`, compiler attribute header.
- **Integration role**: Shared SW/FW interchange format for optional/ordered-flexible parameter blocks.
- **Risks**:
  - `tlv_value_get` uses `uint32_t` cast for pointer arithmetic/end check; risky on wider address spaces.
  - Caller must ensure buffer validity and proper alignment/size; helper does limited validation.
  - `tlv_next` returns `NULL` on non-4-byte length alignment, potentially truncating parse silently.
- **Study notes**: Good candidate for hardening with `uintptr_t` and stronger bounds checks.

---

### `sources/multimedia/sof/src/include/sof/ut.h`
- **Purpose**: Macro controlling symbol visibility for unit-testability.
- **Important symbols/config**:
  - `UT_STATIC` expands to empty for `UNIT_TEST`, `__ZEPHYR__`, or `CONFIG_LIBRARY_STATIC`; otherwise `static`.
- **Dependencies**: compile-time defines only.
- **Integration role**: Lets normally-static functions become externally visible in test/library builds.
- **Risks**: Visibility changes can alter linkage expectations if build flags are inconsistent.
- **Study notes**: Useful indicator when encountering duplicate symbol/link surprises between test and production configs.

