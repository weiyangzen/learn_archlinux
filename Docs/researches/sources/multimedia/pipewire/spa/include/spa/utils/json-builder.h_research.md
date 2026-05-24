# Research: sources/multimedia/pipewire/spa/include/spa/utils/json-builder.h

Source group: `group-025562-73e5c91c348e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/include/spa/utils/ansi.h`
- **Purpose:** Central ANSI escape-string constants for colored/styled terminal output.
- **Important symbols/config:** `SPA_ANSI_*` for reset/styles, foreground/background, bright/bold/dark variants.
- **Dependencies:** None beyond C string literals.
- **Integration role:** Used by text-formatting utilities (notably JSON pretty/color output) to avoid hardcoded escape sequences elsewhere.
- **Risks:** Terminal-dependent rendering; raw escapes can pollute non-TTY logs if caller doesn’t gate color output.
- **Study notes:** Pure macro header; no runtime logic.

### `sources/multimedia/pipewire/spa/include/spa/utils/atomic.h`
- **Purpose:** Small wrapper layer over GCC/Clang `__atomic_*` builtins.
- **Important symbols/config:** `SPA_ATOMIC_CAS/INC/DEC/LOAD/STORE/XCHG`; seqlock helpers `SPA_SEQ_*`.
- **Dependencies:** Compiler atomic builtins; GNU statement-expression style.
- **Integration role:** Shared lock-free primitives for ring buffers/state flags/counters across SPA internals.
- **Risks:** Hardcoded `__ATOMIC_SEQ_CST` for most ops may be conservative/slower; macro arguments must be side-effect-safe.
- **Study notes:** `SPA_LOAD_ONCE`/`SPA_STORE_ONCE` are relaxed and expect pointer arguments (different calling style than other macros).

### `sources/multimedia/pipewire/spa/include/spa/utils/cleanup.h`
- **Purpose:** RAII-like cleanup helpers for C (`__cleanup__`, pointer/fd steal-and-clear helpers).
- **Important symbols/config:** `spa_exchange`, `spa_steal_ptr`, `spa_clear_ptr`, `spa_steal_fd`, `spa_clear_fd`, `spa_autofree`, `spa_autoclose`, `spa_autoptr(FILE|DIR)`.
- **Dependencies:** `errno.h`, `unistd.h`, `stdlib.h`, `stdio.h`, `dirent.h`; GCC/Clang attribute support.
- **Integration role:** Reduces leak/error-path complexity in SPA code by standardizing ownership transfer and cleanup.
- **Risks:** Attribute-based auto-cleanup is compiler-dependent; semantics rely on correct lvalue usage and destructor signatures.
- **Study notes:** Cleanup functions preserve `errno`, which is important for error-path correctness.

### `sources/multimedia/pipewire/spa/include/spa/utils/defs.h`
- **Purpose:** Core portability/utility foundation header for SPA.
- **Important symbols/config:** static-assert/alignment shims, branch prediction (`SPA_LIKELY`), flag ops, pointer math, rounding/scaling, attribute macros, asserts, memory helpers, `spa_ptrinside`, `spa_alloca`, time constants.
- **Dependencies:** C std headers + compiler extensions (`__builtin_*`, statement expressions, attributes).
- **Integration role:** Almost every SPA header relies on these macros/types; this is the shared “base layer.”
- **Risks:** Heavy macro use can hide side effects; GNU extensions reduce strict portability; assert/debug macros write to `stderr` and may abort.
- **Study notes:** `SPA_FLAG_CLEAR` includes a compile-time truncation guard; pointer-bound checks (`spa_ptrinside`) are key for safe parser/buffer logic.

### `sources/multimedia/pipewire/spa/include/spa/utils/dict.h`
- **Purpose:** Lightweight immutable-ish key/value dictionary abstraction.
- **Important symbols/config:** `struct spa_dict_item`, `struct spa_dict`, `SPA_DICT_FLAG_SORTED`, `spa_dict_qsort`, `spa_dict_lookup_item`, `spa_dict_lookup`.
- **Dependencies:** `string.h`, `defs.h`, libc `qsort`/`bsearch`.
- **Integration role:** Standard metadata/property container used broadly across SPA/PipeWire objects.
- **Risks:** `spa_dict_qsort` casts away const on `items`; caller must ensure backing storage is writable and stable.
- **Study notes:** Lookup path is O(log n) only when sorted flag is set correctly; otherwise O(n).

### `sources/multimedia/pipewire/spa/include/spa/utils/dll.h`
- **Purpose:** Delay-locked-loop utility for clock/error smoothing.
- **Important symbols/config:** `struct spa_dll` state (`z1/z2/z3`, `w0/w1/w2`), `spa_dll_set_bw`, `spa_dll_update`, `SPA_DLL_BW_MIN/MAX`.
- **Dependencies:** `math.h`, `defs.h`.
- **Integration role:** Timing/rate adaptation building block (audio/video synchronization paths).
- **Risks:** No parameter validation (`period`, `rate`, bandwidth sanity left to caller).
- **Study notes:** `spa_dll_set_bw` must be called before useful `spa_dll_update` behavior.

### `sources/multimedia/pipewire/spa/include/spa/utils/endian.h`
- **Purpose:** Endianness/byteswap compatibility shim across platforms.
- **Important symbols/config:** Defines `__BYTE_ORDER` and `bswap_*` mappings for MidnightBSD/Windows; otherwise includes `<endian.h>`/`<byteswap.h>`.
- **Dependencies:** Platform headers.
- **Integration role:** Normalizes byte-order helpers for protocol/format code.
- **Risks:** Assumes little-endian on `_WIN32` path; platform macro coverage is selective.
- **Study notes:** Pure compatibility glue, no runtime logic.

### `sources/multimedia/pipewire/spa/include/spa/utils/enum-types.h`
- **Purpose:** Static enum-to-type-info tables for selected SPA enums.
- **Important symbols/config:** `spa_type_direction[]`, `spa_type_choice[]`, `SPA_TYPE_INFO_*` naming constants.
- **Dependencies:** `spa/utils/type.h`, `spa/pod/pod.h`.
- **Integration role:** Enables introspection/debug/name mapping for enum POD values.
- **Risks:** Static tables must stay in sync with enum definitions (`SPA_DIRECTION_*`, `SPA_CHOICE_*`).
- **Study notes:** Ends with sentinel `{0,0,NULL,NULL}` entries for iteration.

### `sources/multimedia/pipewire/spa/include/spa/utils/hook.h`
- **Purpose:** Generic callback interface/hook-list framework (single-interface + multi-listener patterns).
- **Important symbols/config:** `spa_callbacks`, `spa_interface`, `spa_hook`, `spa_hook_list`, call/check macros (`spa_interface_call`, `spa_hook_list_call`, etc.).
- **Dependencies:** `defs.h`, `list.h`.
- **Integration role:** Core event/callback dispatch mechanism across SPA interfaces and listener lists.
- **Risks:** Macro-heavy API with weak type safety beyond compile-time member checks; lifecycle errors possible if hooks removed during callbacks without safe patterns.
- **Study notes:** Cursor-based iteration in `spa_hook_list_do_call` is designed to tolerate mutation during callback dispatch.

### `sources/multimedia/pipewire/spa/include/spa/utils/json-builder.h`
- **Purpose:** Structured JSON emitter with optional pretty-printing, relaxed “simple” format, and ANSI color output.
- **Important symbols/config:** `struct spa_json_builder`, flags (`INDENT/SPACE/PRETTY/COLOR/SIMPLE/RAW/CLOSE`), object/array add helpers, `spa_json_builder_reformat`.
- **Dependencies:** `defs.h`, `ansi.h`, `json.h`, `cleanup.h`, libc stdio (`open_memstream`, `fmemopen`, `vasprintf`).
- **Integration role:** Used to generate machine and human readable JSON diagnostics/config text.
- **Risks:** Depends on GNU/POSIX stdio extensions; recursive reformat path can be deep for deeply nested input; output correctness depends on parser classification helpers.
- **Study notes:** Supports “simple” key/value syntax (`=` and unquoted simple strings) in addition to strict JSON quoting behavior.

### `sources/multimedia/pipewire/spa/include/spa/utils/json-core.h`
- **Purpose:** Relaxed JSON tokenizer/parser core plus primitive parse/format helpers.
- **Important symbols/config:** `struct spa_json`, `spa_json_next`, error reporting (`spa_json_get_error`), type predicates/parsers (`is_*`, `parse_*`), string decode/encode helpers.
- **Dependencies:** `defs.h`, `string.h`, libc math/string.
- **Integration role:** Base parser consumed by JSON utils, JSON builder, and JSON→POD conversion.
- **Risks:** Complex state machine; permissive grammar (comments, bare tokens, `=` separators) can diverge from strict JSON expectations; recursive container handling depth-limited via internal stack scheme.
- **Study notes:** Error propagation bubbles to parent iterators; `spa_json_is_json_number` uses DFA for strict JSON-number classification.

### `sources/multimedia/pipewire/spa/include/spa/utils/json-pod.h`
- **Purpose:** Convert JSON values into SPA POD structures using type metadata.
- **Important symbols/config:** `spa_json_to_pod_part`, `spa_json_to_pod_checked`, recursive object/array conversion with `spa_pod_builder_*`.
- **Dependencies:** `json.h`, `pod.h`, `pod/builder.h`, `debug/types.h`, `string.h`.
- **Integration role:** Bridge between text/config JSON and internal typed POD parameter system.
- **Risks:** Recursive conversion complexity; string path uses `alloca` (guarded by `len <= 8192`); behavior depends on completeness of type-info tables.
- **Study notes:** For object keys, it resolves symbolic names through debug type tables, with numeric fallback parsing.

### `sources/multimedia/pipewire/spa/include/spa/utils/json.h`
- **Purpose:** Convenience wrappers over `json-core` for common object/array/value workflows.
- **Important symbols/config:** `spa_json_begin`, `spa_json_get_*`, `spa_json_enter_*`, `spa_json_object_next/find`, `spa_json_str_object_find`, `spa_json_str_array_uint32`.
- **Dependencies:** `json-core.h`, libc/alloca.
- **Integration role:** Higher-level parser API used by callers that don’t need raw tokenizer control.
- **Risks:** `alloca` in search helper; relaxed/strict container entry behavior can surprise if caller assumes one mode.
- **Study notes:** `spa_json_begin_*_relax` accepts non-bracket top-level forms by reinitializing parser state.

### `sources/multimedia/pipewire/spa/include/spa/utils/keys.h`
- **Purpose:** Canonical property-key string constants for SPA plugins/devices/nodes.
- **Important symbols/config:** `SPA_KEY_*` namespace (object/media/API backends: ALSA, V4L2, libcamera, bluez5, JACK, etc.).
- **Dependencies:** None.
- **Integration role:** Prevents key spelling drift across producers/consumers of property dictionaries.
- **Risks:** ABI-like contract at string level; renames/breaks ripple across ecosystem.
- **Study notes:** Some keys explicitly document value format (e.g., JSON list for ALSA split positions).

### `sources/multimedia/pipewire/spa/include/spa/utils/list.h`
- **Purpose:** Intrusive doubly-linked list primitive with iteration macros.
- **Important symbols/config:** `struct spa_list`, init/insert/remove helpers, `spa_list_for_each*`, safe iteration, cursor iteration utilities.
- **Dependencies:** `defs.h`.
- **Integration role:** Fundamental container used by hooks and many SPA internal registries.
- **Risks:** Intrusive API requires strict ownership/lifetime discipline; misuse can corrupt links.
- **Study notes:** `spa_list_is_initialized` checks `prev` only; callers must initialize before use.

### `sources/multimedia/pipewire/spa/include/spa/utils/names.h`
- **Purpose:** Canonical factory/interface name strings for SPA plugin discovery and instantiation.
- **Important symbols/config:** `SPA_NAME_*` (support interfaces, audio/video processors, backend factories for ALSA/BlueZ/V4L2/libcamera/JACK/Vulkan).
- **Dependencies:** None.
- **Integration role:** Shared naming contract between plugin factories and discovery/loader code.
- **Risks:** String compatibility is critical for runtime lookup; typos/changes break factory resolution.
- **Study notes:** Contains aliases (e.g., BlueZ A2DP names mapped to media source/sink family).

### `sources/multimedia/pipewire/spa/include/spa/utils/overflow.h`
- **Purpose:** Thin wrappers for checked arithmetic overflow builtins.
- **Important symbols/config:** `spa_overflow_add/sub/mul`.
- **Dependencies:** Compiler builtins (`__builtin_*_overflow`).
- **Integration role:** Safer integer math helper for bounds/size calculations.
- **Risks:** Compiler support requirement; macro argument side effects still matter.
- **Study notes:** Minimal and explicit, good drop-in for allocation-size math guards.

### `sources/multimedia/pipewire/spa/include/spa/utils/ratelimit.h`
- **Purpose:** Simple burst/interval rate limiter for suppressing repetitive actions (typically logs).
- **Important symbols/config:** `struct spa_ratelimit` fields; `spa_ratelimit_test(now)` returns `-1` when blocked, otherwise count of previously suppressed events on window rollover.
- **Dependencies:** `defs.h`.
- **Integration role:** Shared mechanism to throttle noisy event reporting.
- **Risks:** Caller must provide monotonic `now`; no thread-safety built in.
- **Study notes:** Return value encodes useful “suppressed count” signal for summary logging.

### `sources/multimedia/pipewire/spa/include/spa/utils/result.h`
- **Purpose:** Result-code helpers for sync/async SPA APIs.
- **Important symbols/config:** `SPA_ASYNC_BIT`, `SPA_RESULT_IS_*`, `SPA_RESULT_RETURN_ASYNC`, `spa_strerror`.
- **Dependencies:** `errno.h`, `defs.h`.
- **Integration role:** Standardizes interpretation of negative errno-style errors vs async sequence tokens.
- **Risks:** Async encoding depends on reserved bit convention; callers must not treat all nonnegative values identically without `IS_ASYNC` checks.
- **Study notes:** `spa_strerror` maps async to `EINPROGRESS`.

### `sources/multimedia/pipewire/spa/include/spa/utils/ringbuffer.h`
- **Purpose:** Lock-free single ringbuffer index/data helpers.
- **Important symbols/config:** `struct spa_ringbuffer {readindex, writeindex}`, atomic index getters/updaters, wrap-aware read/write copy helpers.
- **Dependencies:** `defs.h`, `string.h`, compiler atomics.
- **Integration role:** Core buffer primitive for streaming/media producer-consumer paths.
- **Risks:** Assumes caller enforces buffer size/modulo discipline and single-writer/single-reader style semantics; no built-in bounds enforcement.
- **Study notes:** Uses acquire/release ordering on cross-thread index publication/consumption.

### `sources/multimedia/pipewire/spa/include/spa/utils/string.h`
- **Purpose:** String comparison/parsing/format helpers with locale-safe numeric parsing.
- **Important symbols/config:** `spa_streq/strneq`, prefix/suffix checks, `spa_ato*`, `spa_strtof/strtod`, safe printf wrappers, `spa_dtoa`, `spa_strbuf`.
- **Dependencies:** `defs.h`, locale APIs (`newlocale`/`uselocale`), stdlib/string/stdio.
- **Integration role:** Common parsing/formatting substrate used by JSON/type utilities and config parsing.
- **Risks:** Locale objects are lazily initialized static state (potential thread-init race concerns on some toolchains); conversion helpers require strict full-string parse.
- **Study notes:** `spa_vscnprintf` intentionally caps return to `size-1`, unlike raw `vsnprintf` semantics.

### `sources/multimedia/pipewire/spa/include/spa/utils/type-info.h`
- **Purpose:** Root static type registry table (`spa_types`) mapping numeric SPA type IDs to names/parents/subtables.
- **Important symbols/config:** `spa_types[]` entries for core POD/object/event/command domains and imported subsystem tables.
- **Dependencies:** `defs.h`, `type.h`, `enum-types.h`, plus monitor/node/param/control type-info headers.
- **Integration role:** Central introspection map used by debug, conversion, and type-resolution code.
- **Risks:** Table consistency across included subsystem type tables is essential; drift causes wrong name/type lookups.
- **Study notes:** Uses sentinel terminator and supports compile-time root override via `SPA_TYPE_ROOT`.

### `sources/multimedia/pipewire/spa/include/spa/utils/type.h`
- **Purpose:** Defines SPA type ID enum space and helper functions for type-name conversion/matching.
- **Important symbols/config:** `SPA_TYPE_*` enum ranges (basic/pointer/event/command/object/vendor), `SPA_TYPE_INFO_*` name prefixes, `struct spa_type_info`, lookup helpers.
- **Dependencies:** `defs.h`, `string.h`.
- **Integration role:** Canonical type system backbone for POD/object metadata and introspection.
- **Risks:** Enum IDs are wire/ABI-significant; changes require strict compatibility management.
- **Study notes:** `spa_type_from_short_name`/`to_*` helpers are linear scans over type-info arrays, fine for small static tables.

