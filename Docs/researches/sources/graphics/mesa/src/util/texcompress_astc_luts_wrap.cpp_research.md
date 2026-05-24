# Research: sources/graphics/mesa/src/util/texcompress_astc_luts_wrap.cpp

Source group: `group-021771-284d062eb6a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/texcompress_astc.cpp`
- Purpose: Full software decoder for `GL_KHR_texture_compression_astc_ldr` (ASTC 2D LDR), outputting RGBA blocks (UNORM8 or FP16 path for non-sRGB).
- Important symbols/configuration: `Decoder`, `Block`, `decode_error::type`, `InputBitVector`/`OutputBitVector`, endpoint/weight unpack+unquantize paths, partition selection (`hash52`, `select_partition`), `_mesa_unpack_astc_2d_ldr`.
- Dependencies: `texcompress_astc.h`, `util/half_float.h`, Mesa format helpers (`util_format_description`, `util_format_is_srgb`), `macros.h`.
- Integration role: CPU fallback decode path for ASTC textures in Mesa util; per-block decode used by higher-level texture upload/unpack flows.
- Risks: Many spec edge cases are explicitly TODO (notably 3D/HDR paths), complex bitfield parsing is fragile, and unsupported encodings return magenta error color which can hide root cause if not logged.
- Study notes: Read `Block::decode()` as pipeline entry, then follow `decode_block_mode` → CEM/endpoint sizing → weight unpack/infill → `write_decoded`.

### `sources/graphics/mesa/src/util/texcompress_astc.h`
- Purpose: C-facing API declaration for ASTC 2D LDR unpack.
- Important symbols/configuration: `_mesa_unpack_astc_2d_ldr(...)`.
- Dependencies: `util/format/u_format.h`, `inttypes.h`.
- Integration role: Public util header consumed by callers needing ASTC software decode.
- Risks: Interface assumes correct `pipe_format` and strides; no safety policy described in header.
- Study notes: Keep in sync with implementation expectations (block layout, output format assumptions).

### `sources/graphics/mesa/src/util/texcompress_astc_luts.cpp`
- Purpose: Builds reusable ASTC decoder LUTs (endpoint/weight unquantization, trit/quint decode helpers, partition tables).
- Important symbols/configuration: `Granite::ASTCLutHolder`, `build_astc_unquant_weight_lut`, `build_astc_unquant_endpoint_lut`, `astc_select_partition`, `PartitionTable`.
- Dependencies: STL (`vector`, `unordered_map`, `mutex`), `texcompress_astc_luts.h`.
- Integration role: Precomputed tables for faster ASTC decode paths (especially GPU/compute-oriented decoders and wrapper export).
- Risks: Global singleton + mutable maps can grow over time; partition table keying (`width * 16 + height`) assumes small bounded dimensions.
- Study notes: Compare formulas here against `texcompress_astc.cpp` unquantization to validate algorithm parity.

### `sources/graphics/mesa/src/util/texcompress_astc_luts.h`
- Purpose: Declares ASTC quantization mode metadata and LUT holder layout.
- Important symbols/configuration: `ASTCQuantizationMode`, `astc_quantization_modes`, `astc_weight_modes`, `ASTCLutHolder`, `get_astc_luts()`.
- Dependencies: C++ STL containers/mutex.
- Integration role: Shared definition for LUT producer and C wrapper exporter.
- Risks: Static mode tables must stay spec-correct; silent mismatch would poison all decodes.
- Study notes: `color_endpoint.lut[9][128][4]` encodes `(bits,trits,quints,unquant_offset)` selection metadata.

### `sources/graphics/mesa/src/util/texcompress_astc_luts_wrap.cpp`
- Purpose: C bridge exposing Granite LUT buffers and partition tables to non-C++ callers.
- Important symbols/configuration: `_mesa_init_astc_decoder_luts`, `_mesa_get_astc_decoder_partition_table`.
- Dependencies: `texcompress_astc_luts_wrap.h`, `texcompress_astc_luts.h`, `PIPE_FORMAT_*` enums.
- Integration role: Allows Mesa C codepaths to consume C++-generated ASTC LUT assets.
- Risks: Returns raw pointers to singleton-owned memory; caller must treat as read-only and lifetime-tied to process.
- Study notes: Formats in holder (`R16G16B16A16_UINT`, `R8_UINT`, etc.) define how LUTs should be interpreted downstream.

### `sources/graphics/mesa/src/util/texcompress_astc_luts_wrap.h`
- Purpose: C ABI for ASTC LUT export.
- Important symbols/configuration: `astc_decoder_lut`, `astc_decoder_lut_holder`, init/get APIs.
- Dependencies: `format/u_formats.h`.
- Integration role: Stable interop layer between C and C++ utility code.
- Risks: Type-erased `void *data` requires strict format/size handling by consumers.
- Study notes: This wrapper is metadata-only; ownership and synchronization stay in `Granite::ASTCLutHolder`.

### `sources/graphics/mesa/src/util/texcompress_rgtc_tmp.h`
- Purpose: Template include implementing RGTC fetch/encode logic for different scalar types via macros (`TAG`, `TYPE`, `T_MIN/T_MAX`).
- Important symbols/configuration: `TAG(fetch_texel_rgtc)`, `TAG(encode_rgtc_ubyte)`, `TAG(write_rgtc_encoded_channel)`, multi-strategy error search (`alphablockerror1/2/3`).
- Dependencies: Preprocessor specialization from includer; optional `RGTC_DEBUG`.
- Integration role: Shared algorithm body reused to generate typed RGTC encoder/decoder functions.
- Risks: Dense heuristic math and packed-bit writes are hard to audit; template-macro style reduces type safety and debuggability.
- Study notes: Focus on endpoint mode selection (`alpha0 > alpha1` vs special min/max mode) and how per-texel 3-bit indices are emitted.

### `sources/graphics/mesa/src/util/thread_sched.c`
- Purpose: Mesa thread affinity policy helper (pinning or “L3 chasing”).
- Important symbols/configuration: `util_thread_scheduler_enabled`, `util_thread_scheduler_init_state`, `util_thread_sched_apply_policy`, env `mesa_pin_threads`.
- Dependencies: `u_cpu_detect.h` (topology info), `u_debug.h`, thread affinity helpers from util thread layer.
- Integration role: Used by multithreaded paths (GL thread, threaded context, submit thread) to improve locality/perf on multi-CCD CPUs.
- Risks: Affinity policies are x86-only here; pinning can hurt scheduling fairness; behavior depends on accurate CPU topology mapping.
- Study notes: `sched_state` is per-context memoization preventing redundant affinity calls.

### `sources/graphics/mesa/src/util/thread_sched.h`
- Purpose: Public API and thread role enum for scheduler policy module.
- Important symbols/configuration: `enum util_thread_name`, apply/init/enabled functions.
- Dependencies: `u_thread.h`, `compiler.h`.
- Integration role: Contracts thread-role names used in policy decisions.
- Risks: Role enum growth requires synchronized policy updates.
- Study notes: `UTIL_THREAD_APP_CALLER` is intentionally excluded from L3-chasing moves in implementation.

### `sources/graphics/mesa/src/util/timespec.h`
- Purpose: Inline utility math/conversion helpers for `timespec`.
- Important symbols/configuration: `timespec_add/sub`, saturating subtract, nsec/msec/usec conversions, proto pack/unpack, ordering/equality helpers.
- Dependencies: `c11/time.h`, `macros.h`, integer helpers.
- Integration role: Common timing primitive used across synchronization/timeouts/protocol code.
- Risks: Boundary handling is subtle (normalization, overflow of `time_t`, signed/unsigned mixing); misuse can silently wrap.
- Study notes: `timespec_add_nsec` is the most critical function to audit for overflow correctness.

### `sources/graphics/mesa/src/util/u_atomic.c`
- Purpose: Fallback weak implementations for 64-bit GCC `__sync_*_8` atomics when platform/compiler lacks native support.
- Important symbols/configuration: mutex-backed `__sync_add_and_fetch_8`, `__sync_sub_and_fetch_8`, fetch variants, CAS.
- Dependencies: `pthread`, compile guards `MISSING_64BIT_ATOMICS`, `HAVE_PTHREAD`, optional clang symbol remap pragmas.
- Integration role: Link-time safety net enabling code that expects legacy GCC sync intrinsics.
- Risks: Global mutex serializes all 64-bit atomics (contention/perf), and weak symbol interplay can be toolchain-sensitive.
- Study notes: Confirm build config paths that activate this file; many targets will never compile it.

### `sources/graphics/mesa/src/util/u_atomic.h`
- Purpose: Cross-platform atomic abstraction macros and helpers.
- Important symbols/configuration: `p_atomic_*` ops (set/read/inc/dec/add/fetch/cmpxchg/xchg), backend selection (GCC/MSVC/Solaris/unlocked), aligned wrapper types `p_atomic_int64_t`/`p_atomic_uint64_t`.
- Dependencies: compiler/OS macros, intrinsics headers, optional GCC `__atomic` builtins.
- Integration role: Core primitive used throughout util and drivers for lock-free state and once-fastpaths.
- Risks: Macro-heavy polymorphism can hide type bugs; memory-order semantics differ by backend path (`__atomic` vs legacy `__sync` vs plain loads/stores).
- Study notes: Pay attention to `p_atomic_read` semantics on each backend when reasoning about data races.

### `sources/graphics/mesa/src/util/u_call_once.c`
- Purpose: Slow-path implementation to extend C11 `call_once` with data argument.
- Important symbols/configuration: `util_call_once_data_slow`, thread-local `call_once_context`, trampoline `util_call_once_data_slow_once`.
- Dependencies: `c11/threads` once machinery via header.
- Integration role: Backing implementation for hot-path inline wrapper in `u_call_once.h`.
- Risks: Thread-local context means callback data is per-thread transient; re-entrant same-thread misuse could overwrite context.
- Study notes: Correctness relies on `call_once` invoking trampoline synchronously in caller thread.

### `sources/graphics/mesa/src/util/u_call_once.h`
- Purpose: Fast-path “once” wrappers with optional data payload.
- Important symbols/configuration: `util_once_flag`, `UTIL_ONCE_FLAG_INIT`, `util_call_once`, `util_call_once_data`.
- Dependencies: `c11/threads.h`, `u_atomic.h`, `macros.h`.
- Integration role: Widely used low-overhead one-time initialization utility.
- Risks: `called` flag is an optimization shadow of `once_flag`; ordering assumptions depend on atomic semantics of backend.
- Study notes: Pattern avoids repeated `call_once` cost on hot paths by checking `called` first.

### `sources/graphics/mesa/src/util/u_cpu_detect.c`
- Purpose: One-time CPU capability and topology detection across many architectures/OSes.
- Important symbols/configuration: `_util_cpu_detect_once`, CPUID/xgetbv probes, per-arch capability checks, env overrides (`GALLIUM_OVERRIDE_CPU_CAPS`, `GALLIUM_NOSSE`, etc.), `get_cpu_topology`.
- Dependencies: platform headers (`auxv`, `sysctl`, Windows APIs, sched affinity), `u_debug`, `u_math`, `os_file`, `u_cpu_detect.h`.
- Integration role: Foundational runtime feature gating for SIMD paths, thread scheduling, and architecture-specific optimizations.
- Risks: Very platform-conditional; affinity probing and CPUID logic are fragile to OS/container restrictions; topology allocation (`L3_affinity_mask`) lifetime is process-global.
- Study notes: Understand flow as detect CPU count → ISA features → overrides → vector width → topology mapping → publish atomically.

### `sources/graphics/mesa/src/util/u_cpu_detect.h`
- Purpose: CPU caps data model and accessor API.
- Important symbols/configuration: `struct util_cpu_caps_t`, `_util_cpu_caps_state_t`, `util_get_cpu_caps()`, `UTIL_MAX_CPUS`, `U_CPU_INVALID_L3`.
- Dependencies: `u_atomic.h`, `u_thread.h`, `macros.h`.
- Integration role: Global read-only capability interface for all Mesa subsystems.
- Risks: Struct growth affects ABI/source compatibility for direct users; `ATTRIBUTE_CONST` accessor relies on subtle “observable state” assumptions.
- Study notes: `util_get_cpu_caps()` uses atomic `detect_done` + `call_once` to publish fully initialized snapshot.

### `sources/graphics/mesa/src/util/u_debug.c`
- Purpose: Runtime debug option parsing, debug logging, and flag parsing utilities.
- Important symbols/configuration: `_debug_vprintf`, `debug_get_option*`, `debug_parse_*`, `debug_dump_flags/enum`, `_util_debug_message`, Windows dialog suppression helper.
- Dependencies: `u_atomic`, `u_string`, `u_math`, `c11/threads`, OS option/log helpers.
- Integration role: Central plumbing for env-driven debug behavior across Mesa.
- Risks: Static buffers in logging paths can truncate; option parsing is permissive and silent on malformed values.
- Study notes: `GALLIUM_PRINT_OPTIONS` enables option-read trace output globally.

### `sources/graphics/mesa/src/util/u_debug.h`
- Purpose: Public debug utility API/macros (logging, warnings, option helpers, one-time option caches, callback channel).
- Important symbols/configuration: `debug_printf`, `util_debug_callback`, `util_debug_message` macro, `DEBUG_GET_ONCE_*` macro family.
- Dependencies: `os_misc`, `u_atomic`, detect/macros headers.
- Integration role: Header-level contract used broadly by util/drivers/frontends.
- Risks: Macro APIs can hide side effects; debug prints compiled out in non-`MESA_DEBUG` paths can change behavior expectations.
- Study notes: One-time option macros store parsed values in static locals with atomic init guard.

### `sources/graphics/mesa/src/util/u_debug_memory.c`
- Purpose: Debug allocator with guard headers/footers, leak reporting, and corruption checks.
- Important symbols/configuration: `debug_malloc/free/calloc/realloc`, `debug_memory_begin/end`, `debug_memory_check(_block)`, magic markers, intrusive allocation list.
- Dependencies: `simple_mtx`, `u_debug`, `u_debug_stack`, `os_memory(_debug)`, list utilities.
- Integration role: Optional diagnostic memory instrumentation for Mesa debugging builds/configs.
- Risks: Global list and locks add overhead; with `DEBUG_FREED_MEMORY=0`, use-after-free detection is limited; with it enabled, memory growth is unbounded.
- Study notes: Footer magic catches overruns; leak reporting keyed by allocation sequence numbers.

### `sources/graphics/mesa/src/util/u_debug_stack.c`
- Purpose: Platform-dependent stack backtrace capture and printing.
- Important symbols/configuration: `debug_backtrace_capture/dump/print`; libunwind backend, Windows `CaptureStackBackTrace`, x86 frame-pointer fallback.
- Dependencies: `u_debug_symbol`, `simple_mtx`, `hash_table`, platform unwind APIs.
- Integration role: Used by debug memory/tools and diagnostics to produce call stacks.
- Risks: Quality depends on platform/toolchain unwind support; fallback methods may miss/garble frames.
- Study notes: libunwind path interns proc names in hash table for reuse.

### `sources/graphics/mesa/src/util/u_debug_stack.h`
- Purpose: Backtrace frame struct and API declarations.
- Important symbols/configuration: `struct debug_stack_frame` dual layout (`libunwind/Android` vs generic function pointer), capture/dump/print APIs.
- Dependencies: optional `libunwind`, OS detect headers.
- Integration role: Shared interface consumed by debug modules.
- Risks: ABI/layout depends on compile-time macros; mismatched compilation units would break assumptions.
- Study notes: Header explicitly warns about Windows struct constraints when not using libunwind.

### `sources/graphics/mesa/src/util/u_debug_stack_android.cpp`
- Purpose: Android-specific stack trace backend using `libbacktrace` when enabled.
- Important symbols/configuration: `WITH_LIBBACKTRACE` path, symbol interning hash table, implementations of capture/dump/print; no-op stubs otherwise.
- Dependencies: Android `backtrace/Backtrace.h`, `simple_mtx`, Mesa hash table.
- Integration role: Replaces generic stack backend for Android builds.
- Risks: If `WITH_LIBBACKTRACE` disabled, debug stack APIs become inert on Android.
- Study notes: Captured frames include map name and relative offsets for better symbolization.

### `sources/graphics/mesa/src/util/u_debug_symbol.c`
- Purpose: Symbol name resolution helpers (notably Windows dbghelp/mgwhelp dynamic path) with caching.
- Important symbols/configuration: `debug_symbol_name`, `debug_symbol_print`, `debug_symbol_name_cached`, `getDbgHelpProcAddress`.
- Dependencies: Windows dbghelp APIs (dynamic dispatch), Mesa hash table, threading mutex.
- Integration role: Used by backtrace dumping and diagnostics for readable symbols.
- Risks: Cache is process-global and never freed; Windows symbol init/reinit behavior can be environment-sensitive.
- Study notes: On unsupported paths it degrades gracefully to raw pointer formatting.

### `sources/graphics/mesa/src/util/u_debug_symbol.h`
- Purpose: Symbol lookup API declarations.
- Important symbols/configuration: name resolve/print/cache functions.
- Dependencies: none beyond C/C++ extern guards.
- Integration role: Thin interface used by stack/backtrace utilities.
- Risks: Cached name lifetime is effectively process-long; callers should not free returned strings.
- Study notes: `debug_symbol_name_cached` is preferable in repeated debug paths.

### `sources/graphics/mesa/src/util/u_dl.c`
- Purpose: Cross-platform dynamic library loading helpers.
- Important symbols/configuration: `util_dl_open`, `util_dl_get_proc_address`, `util_dl_get_path_from_proc`, `util_dl_close`, `util_dl_error`.
- Dependencies: POSIX `dlopen/dlsym/dladdr` or Windows `LoadLibrary/GetProcAddress`.
- Integration role: Utility layer for runtime loading of optional components/drivers.
- Risks: `util_dl_error` is minimal on Windows (“unknown error”); path resolution behavior varies by platform.
- Study notes: `util_dl_get_path_from_proc` returns heap memory requiring caller free.

### `sources/graphics/mesa/src/util/u_dl.h`
- Purpose: Public dynamic-loading API and platform extension/prefix constants.
- Important symbols/configuration: `UTIL_DL_EXT`, `UTIL_DL_PREFIX`, opaque `util_dl_library`, function typedefs/APIs.
- Dependencies: `detect_os.h`.
- Integration role: Shared contract for modules needing runtime symbol lookup.
- Risks: Filename construction via prefix/ext is platform heuristic, not full SONAME policy.
- Study notes: Keep header/source behavior aligned for all supported OS branches.

### `sources/graphics/mesa/src/util/u_drm.h`
- Purpose: Small inline helpers for DRM modifier list queries.
- Important symbols/configuration: `util_array_contains_u64`, `drm_find_modifier`.
- Dependencies: standard integer/bool headers.
- Integration role: Convenience utility in DRM format/modifier negotiation paths.
- Risks: Linear search; fine for small lists but not for large repeated scans.
- Study notes: `drm_find_modifier` is just semantic alias over generic u64 search.

### `sources/graphics/mesa/src/util/u_dynarray.c`
- Purpose: Defines sentinel symbol `util_dynarray_is_data_stack_allocated`.
- Important symbols/configuration: global unsigned marker.
- Dependencies: `u_dynarray.h`.
- Integration role: Marker identity used by dynarray to distinguish stack-initialized storage from heap/ralloc storage.
- Risks: Requires exactly one definition to preserve address identity semantics.
- Study notes: Functionality lives in header inline code; this file is linkage support.

### `sources/graphics/mesa/src/util/u_dynarray.h`
- Purpose: Generic growable byte-buffer/dynamic-array utility with malloc/ralloc/stack-start modes.
- Important symbols/configuration: `struct util_dynarray`, init/fini/grow/resize/trim/append APIs, iteration macros, stack-init sentinel logic.
- Dependencies: `ralloc.h`, stdlib/string.
- Integration role: Common container primitive across Mesa subsystems.
- Risks: Macro helpers can evaluate arguments in surprising ways; caller must handle NULL returns from growth/resize; no intrinsic thread safety.
- Study notes: `util_dynarray_init_from_stack` enables zero-alloc fast start and lazy heap promotion on growth.

### `sources/graphics/mesa/src/util/u_endian.h`
- Purpose: Compile-time endianness detection and validation macros.
- Important symbols/configuration: `UTIL_ARCH_LITTLE_ENDIAN`, `UTIL_ARCH_BIG_ENDIAN`.
- Dependencies: platform-specific endian headers/macros.
- Integration role: Global endian constants for low-level packing/parsing code.
- Risks: Relies on many platform macro variants; unsupported/new targets hit hard compile error.
- Study notes: Final sanity checks enforce exactly one endian macro true.

### `sources/graphics/mesa/src/util/u_hash_table.c`
- Purpose: Convenience wrappers around Mesa core hash table for pointer-key and FD-key cases.
- Important symbols/configuration: `util_hash_table_create_ptr_keys`, `util_hash_table_create_fd_keys`, `util_hash_table_get`, `util_hash_table_foreach`.
- Dependencies: `util/hash_table.h`, pointer helpers, POSIX `fstat` for FD hashing/equality.
- Integration role: Simplifies common hash table usage patterns in util/drivers.
- Risks: FD-key hashing/equality performs syscalls (`fstat`) and can be expensive or fail in unusual fd states.
- Study notes: FD identity is based on `(st_dev, st_ino, st_rdev)` rather than fd integer value.

### `sources/graphics/mesa/src/util/u_hash_table.h`
- Purpose: Declarations for util hash-table wrappers.
- Important symbols/configuration: create/get/foreach APIs.
- Dependencies: Mesa hash table core headers.
- Integration role: Public lightweight API layer over `_mesa_hash_table_*`.
- Risks: Callback-based foreach can mutate state; caller must preserve table invariants.
- Study notes: Key ownership/lifetime policy is inherited from underlying mesa hash table behavior.

### `sources/graphics/mesa/src/util/u_hexdump.h`
- Purpose: Inline hex dump utility with optional ASCII sidebar and repeated-line collapsing.
- Important symbols/configuration: `u_hexdump(FILE *fp, const uint8_t *hex, size_t cnt, bool with_strings)`.
- Dependencies: stdio/bool and `memcmp`/`fputc` usage.
- Integration role: Debug output helper for binary buffers.
- Risks: Prints directly to caller-provided `FILE*`; not synchronized across threads by itself.
- Study notes: Repeated 16-byte lines are collapsed to `*`, similar to `hexdump -C` style behavior.

