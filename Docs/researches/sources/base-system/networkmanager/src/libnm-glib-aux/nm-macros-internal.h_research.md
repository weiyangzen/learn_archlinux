# Research: sources/base-system/networkmanager/src/libnm-glib-aux/nm-macros-internal.h

Source group: `group-004036-523c07c79b34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-json-aux.c`
- **Purpose:** JSON string-emission helpers plus runtime loading of a Jansson function table (`NMJsonVt`) via `dlopen/dlsym`.
- **Important symbols/config:** `_gstr_append_string_len`, `nm_json_gstr_append_*`, `_nm_json_vt_internal_load`, `_nm_json_vt_init`, `nmtst_json_vt_reset`; gated by `WITH_JANSSON`, `JANSSON_SONAME`, `ASAN_BUILD`, `RTLD_DEEPBIND`.
- **Dependencies:** GLib `GString`/atomics, POSIX `dlopen/dlsym/dlclose`, Jansson ABI symbols.
- **Integration role:** Lets libnm use JSON APIs without hard link-time dependency, and centralizes safe-ish JSON string escaping.
- **Risks:** Dynamic symbol binding can silently leave JSON unavailable (`vt.loaded = FALSE`); escape path has suspicious pointer arithmetic (`n = str - end`) and likely bad handle close on failure (`dlclose(&handle)`), both worth targeted review/tests.
- **Study notes:** Thread-safe one-time init via atomic CAS; test hook can swap real/fake VT.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-json-aux.h`
- **Purpose:** Public/inline interface for JSON formatting, dynamic Jansson VT access, type checks, and typed extraction helpers.
- **Important symbols/config:** `NMJsonVt`, `_nm_json_vt_ptr`, `nm_json_vt()/nm_json_vt_assert()`, `nm_json_is_*`, `nm_jansson_json_as_*`; optional `NM_VALUE_TYPE_DEFINE_FUNCTIONS` block for `NMValueType` conversion.
- **Dependencies:** GLib atomics/string formatting; `nm-value-type.h`; Jansson-compatible struct layout/types.
- **Integration role:** Main abstraction boundary that prevents accidental direct Jansson ABI usage in callers.
- **Risks:** Many macros evaluate args multiple times if misused; custom refcount helpers explicitly not thread-safe per object instance.
- **Study notes:** `nm_jansson_json_as_*` returns tri-state (`0` missing, `<0` error, `>0` success), good to preserve in callers.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-keyfile-aux.c`
- **Purpose:** Refcounted keyfile-backed mini-DB for one group, with dirty tracking, pruning, persistence, and logging callbacks.
- **Important symbols/config:** `NMKeyFileDB`, lifecycle (`new/start/ref/unref/destroy`), mutators (`set/remove/prune`), persistence (`to_file`), temp cleanup (`prune_tmp_files`), `_IS_KEY_FILE_DB` invariants.
- **Dependencies:** GLib `GKeyFile`, filesystem helpers (`nm_utils_file_get_contents`, `nm_utils_find_mkstemp_files`), libc I/O/syscalls.
- **Integration role:** Used by settings-like components to maintain on-disk key/value state with controlled writeback and pruning.
- **Risks:** Mostly single-threaded assumptions (plain `ref_count`); `destroy()` intentionally turns later usage into assertions, so ownership discipline is required.
- **Study notes:** First `prune()` recreates keyfile to drop unrelated groups/comments; dirty callback fires once per clean→dirty transition.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-keyfile-aux.h`
- **Purpose:** API surface for `NMKeyFileDB`.
- **Important symbols/config:** callback typedefs (`NMKeyFileDBLogFcn`, `NMKeyFileDBGotDirtyFcn`) and all CRUD/persist/prune entry points.
- **Dependencies:** GLib types (`gboolean`, `gsize`, `GKeyFile`, `gpointer`).
- **Integration role:** Contract for higher-level settings code to persist scoped keyfile state.
- **Risks:** No threading guarantees documented in API; callers must respect start/destroy lifecycle.
- **Study notes:** `nm_key_file_add_group()` is exposed utility for “materializing” an empty group.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-logging-base.c`
- **Purpose:** Core level metadata table and minimal logging-level init/printing utilities.
- **Important symbols/config:** `nm_log_level_desc[]`, `_nm_log_parse_level`, `_nm_logging_enabled_value`, `_nm_logging_enabled_init`, `_nm_log_simple_printf`.
- **Dependencies:** syslog constants, GLib string helpers, monotonic clock utility (`nm_utils_clock_gettime_nsec`).
- **Integration role:** Shared low-level behavior for parsing log levels and emitting simple timestamped logs.
- **Risks:** Global `volatile` level is not full synchronization primitive; acceptable for simple threshold reads but not complex state.
- **Study notes:** `_LOGL_KEEP` is normalized to `LOGL_WARN` during init.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-logging-base.h`
- **Purpose:** Declarations/types for logging base layer.
- **Important symbols/config:** `LogLevelDesc`, `nm_log_level_desc`, `_nm_logging_enabled()`, `_nm_logging_enabled_init()`, `_nm_log_simple_printf()`.
- **Dependencies:** `nm-logging-fwd.h`, GLib `GLogLevelFlags`.
- **Integration role:** Common include for modules needing level parsing/threshold checks.
- **Risks:** Inline threshold check relies on external initialization order.
- **Study notes:** Explicit rationale for syslog mapping of TRACE/DEBUG to same syslog severity.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-logging-fwd.h`
- **Purpose:** Forward logging contract: domains, levels, mapping helpers, and macro framework (`_LOGD`, `_LOGW`, etc.).
- **Important symbols/config:** `NMLogDomain`, `NMLogLevel`, `_nm_log_enabled_impl`, `_nm_log_impl`, `nm_log_level_from_syslog`, `nm_log_level_to_syslog`, compile-time `NM_MORE_LOGGING` paths.
- **Dependencies:** system logging semantics, address-family helpers/macros from broader NM headers.
- **Integration role:** Central logging API/macro layer consumed across the codebase.
- **Risks:** Macro-heavy interface can hide control flow and argument evaluation details; requires consistent `_NMLOG_DOMAIN` setup in users.
- **Study notes:** Provides parallel macro families (`_LOG2*`, `_LOG3*`) for secondary domains/channels.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-logging-syslog.h`
- **Purpose:** Helper conversions for syslog severity handling compatible with NM’s internal level semantics.
- **Important symbols/config:** `nm_utils_syslog_coerce_from_nm`, `nm_utils_syslog_to_str`.
- **Dependencies:** `<syslog.h>`.
- **Integration role:** Intended for VPN plugins/consumers that receive NM-mapped syslog levels and need correct display severity.
- **Risks:** Misuse (calling raw `syslog(level,...)` without coercion) causes undesired highlighting/noise.
- **Study notes:** Coercion demotes `LOG_NOTICE->LOG_INFO` and `LOG_INFO->LOG_DEBUG`.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-macros-internal.h`
- **Purpose:** Large internal utility header: RAII cleanup aliases, type-safe casts, string/memory helpers, flag math, assertion wrappers, GObject/property macros, and portability/backport helpers.
- **Important symbols/config:** `gs_*`/`nm_auto_*` cleanup macros, `NM_CONSTCAST*`, `NM_GOBJECT_PROPERTIES_DEFINE*`, `NM_FLAGS_*`, `NM_BACKPORT_SYMBOL`, many stack-allocation helpers (`nm_strndup_a`, `nm_sprintf_bufa`, etc.).
- **Dependencies:** GLib/GIO/GObject, GNU C extensions (`typeof`, statement expressions, `_Generic`), NM base macros.
- **Integration role:** Foundational convenience/safety layer used pervasively by libnm-glib-aux and related modules.
- **Risks:** Complexity and macro metaprogramming increase maintenance/debug burden; portability depends on compiler feature gates. One suspicious inconsistency: `nm_ascii_is_newline()` checks `'\n'` and `'\t'` despite `NM_ASCII_NEWLINE` being `"\n\r"`.
- **Study notes:** Many helpers trade heap allocations for bounded stack use; callers must respect documented size limits.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-obj.h`
- **Purpose:** Minimal base object/class structs compatible with GTypeInstance/GTypeClass layout for hybrid object models.
- **Important symbols/config:** `NMObjBaseInst`, `NMObjBaseClass`, `NM_OBJ_REF_COUNT_STACKINIT`.
- **Dependencies:** GLib type system types (`GTypeInstance`, `GTypeClass`).
- **Integration role:** Enables “NM object” abstractions that can interoperate with GObject type checks without always being full dynamic GTypes.
- **Risks:** Layout-based compatibility requires strict struct discipline; misuse can break runtime type assumptions.
- **Study notes:** Header is intentionally small and conceptual; behavior is in consumers.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-prioq.c`
- **Purpose:** Binary-heap priority queue implementation adapted from systemd.
- **Important symbols/config:** `nm_prioq_init*`, `nm_prioq_put/remove/reshuffle/update/pop`, internal `shuffle_up/down`, `find_item`, optional per-item `idx` tracking with `NM_PRIOQ_IDX_NULL`.
- **Dependencies:** GLib compare function types/macros, standard allocation (`g_renew`, `free`).
- **Integration role:** Generic scheduling/data-structure utility for components needing efficient min-priority retrieval and updates.
- **Risks:** Correctness depends on caller maintaining `idx` contract when provided; data identity is pointer-based.
- **Study notes:** Supports O(log n) updates/removals when `idx` is used, otherwise removal search degrades to O(n).

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-prioq.h`
- **Purpose:** Public struct/API for `NMPrioq`.
- **Important symbols/config:** `NMPrioq`, `NM_PRIOQ_ZERO`, `NM_PRIOQ_IDX_NULL`, `nm_prioq_for_each`, `nm_prioq_size/isempty`.
- **Dependencies:** GLib compare callback types and NM macro annotations.
- **Integration role:** Lightweight embeddable queue type with no opaque allocation requirement.
- **Risks:** Exposed internal struct means ABI/users must not poke `_priv` directly despite visibility.
- **Study notes:** `nm_auto_prioq` cleanup macro encourages scoped lifetime management.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-random-utils.c`
- **Purpose:** Cryptographic random byte/range generation with `getrandom()` primary path and `/dev/urandom` fallback.
- **Important symbols/config:** `getrandom_full`, `dev_random_wait`, `dev_urandom_read_full`, `nm_random_get_bytes`, `nm_random_u64_range`; compile gates `HAVE_GETRANDOM`, `USE_SYS_RANDOM_H`, `SYS_getrandom`.
- **Dependencies:** kernel/random syscalls, poll/open/read helpers, NM fd/time/shared utils.
- **Integration role:** Central entropy provider for components needing secure randomness.
- **Risks:** Fallback path blocks on `/dev/random` readiness once; static `has_waited` is unsynchronized (benign race but not strict TS).
- **Study notes:** Range function uses rejection sampling to avoid modulo bias.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-random-utils.h`
- **Purpose:** Header API for random helpers.
- **Important symbols/config:** `nm_random_get_bytes`, inline `nm_random_u32/u64/bool`, `nm_random_u64_range`.
- **Dependencies:** GLib integer/bool typedefs.
- **Integration role:** Convenience wrappers so callers avoid direct entropy-source handling.
- **Risks:** `nm_random_bool()` uses byte parity (fine for uniform bytes, not configurable).
- **Study notes:** No seeded PRNG here; all values sourced from `nm_random_get_bytes`.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-ref-string.c`
- **Purpose:** Thread-safe interned/refcounted string pool (`NMRefString`) with deduplication by bytes+length.
- **Important symbols/config:** global lock+hash (`gl_lock`, `gl_hash`), `nm_ref_string_new_len`, `nmtst_ref_string_find_len`, `_nm_ref_string_unref_slow_path`, custom hash/equality handling embedded NUL.
- **Dependencies:** GLib atomics, locks, `GHashTable`; NM hash/memory helpers.
- **Integration role:** Reduces duplicate string allocations and enables pointer-equality comparisons for interned strings.
- **Risks:** Global lock can be contention hotspot at high churn; test lookup API explicitly unsafe without external lifetime guarantees.
- **Study notes:** Supports binary-safe interned strings (length-tracked, NUL allowed inside).

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-ref-string.h`
- **Purpose:** Public inline API for `NMRefString` lifecycle, comparisons, upcast helpers, and reset utilities.
- **Important symbols/config:** `NMRefString` layout, `nm_ref_string_ref/unref`, `nm_ref_string_equal/cmp`, `NM_REF_STRING_UPCAST`, `nm_ref_string_reset_*`.
- **Dependencies:** GLib atomics, NM assert/compare macros.
- **Integration role:** Makes ref-string usage cheap in hot paths via inline fast paths and pointer-identity semantics.
- **Risks:** Upcast helpers assume pointer was produced from `NMRefString->str`; misuse yields invalid memory access.
- **Study notes:** `NULL` is treated as valid “empty reference state” for many APIs, but not by `NM_IS_REF_STRING()`.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-secret-utils.c`
- **Purpose:** Secret-handling primitives: explicit zeroization, secure free/copy wrappers, constant-time zero-check, and secure file-read helpers.
- **Important symbols/config:** `nm_explicit_bzero`, `nm_free_secret`, `nm_secret_copy_to_gbytes`, `nm_secret_buf_*`, `nm_utils_memeqzero_secret`, `nm_utils_read_crypto_file*`.
- **Dependencies:** libc/GLib memory APIs, nm file I/O helpers with secret flag.
- **Integration role:** Common safety layer for credentials/keys to reduce plaintext lifetime and accidental leakage.
- **Risks:** Security properties depend on all callers using these APIs consistently; some wrappers assume malloc-owned buffers.
- **Study notes:** `nm_secret_copy_to_gbytes()` deliberately allocates NUL-terminated backing even for binary data.

### `sources/base-system/networkmanager/src/libnm-glib-aux/nm-secret-utils.h`
- **Purpose:** Secret utility declarations plus inline secret-pointer/buffer management macros.
- **Important symbols/config:** `NMSecretPtr`, `NMSecretBuf`, `nm_auto_free_secret`, `nm_auto_clear_secret_ptr`, `nm_secret_mem_{realloc,try_realloc,try_realloc_take}`.
- **Dependencies:** `nm-macros-internal.h`, GLib allocators/types.
- **Integration role:** Standardizes secure ownership transfer, cleanup, and resizing patterns for sensitive memory.
- **Risks:** `*_realloc*` APIs require accurate `cur_len`; wrong lengths can under/over-zero memory.
- **Study notes:** Distinguishes semantics between “try realloc” preserving old buffer vs “try realloc take” always consuming/freeing old buffer.

