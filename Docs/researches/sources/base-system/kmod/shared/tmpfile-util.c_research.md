# Research: sources/base-system/kmod/shared/tmpfile-util.c

Source group: `group-003484-9daa08109543`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/kmod/shared/array.c`
- Purpose: Implements a step-grown dynamic array of `void *` with append, unique-append, pop, remove, sort, and free.
- Important symbols/config: `array_realloc()`, `array_trim()`, `array_append()`, `array_append_unique()`, `array_remove_at()`, `step` growth/shrink policy.
- Dependencies: `shared/util.h` overflow helpers (`uaddsz_overflow`, `umulsz_overflow`), libc `realloc/free/qsort/memmove`.
- Integration role: Generic lightweight container used by higher-level kmod code for pointer lists without ownership semantics.
- Risks: Stores raw pointers only (no deep copy); uniqueness is pointer-identity only; `array_append()` returns `int` index derived from `size_t` (possible truncation at extreme sizes); trim ignores realloc failure by design.
- Study notes: Capacity invariant keeps slack by step units; deletion/pop may shrink gradually, not to exact `count`.

## `sources/base-system/kmod/shared/array.h`
- Purpose: Public declaration of `struct array` and API.
- Important symbols/config: Exposed fields (`array`, `count`, `total`, `step`) allow embedding/in-place composition.
- Dependencies: `<stddef.h>` only.
- Integration role: ABI-visible shared utility header for pointer-array use across modules.
- Risks: Public mutable fields mean callers can violate invariants if modified directly.
- Study notes: No iterator API; callers typically index `array->array[i]` directly.

## `sources/base-system/kmod/shared/elf-note.h`
- Purpose: Macro machinery to emit `.note.dlopen` ELF metadata describing weak `dlopen()` dependencies as JSON.
- Important symbols/config: `ELF_NOTE_DLOPEN_*` constants, `_ELF_NOTE_DLOPEN`, variadic `ELF_NOTE_DLOPEN(...)`, `_SONAME_ARRAY1..5`.
- Dependencies: `macro.h` (`UNIQ_T`, `UNIQ`), C attributes/alignas support.
- Integration role: Build-time binary metadata for tooling/readelf introspection (not runtime logic).
- Risks: Preprocessor JSON generation is brittle; SONAME list limited to 5 entries unless macros extended; provided `_SONAME_ARRAY4/_5` strings appear quote-misaligned and should be rechecked.
- Study notes: Verify emitted payload with `readelf -p .note.dlopen <binary>`.

## `sources/base-system/kmod/shared/hash.c`
- Purpose: String-key hash map with per-bucket sorted dynamic arrays and optional value destructor.
- Important symbols/config: `struct hash`, `struct hash_bucket`, `hash_superfast()`, `hash_add/_unique`, `hash_find` (via `bsearch`), `hash_del`, iterator (`hash_iter_*`), per-bucket growth `step`.
- Dependencies: `shared/util.h` (`align_power2`, `get_unaligned`), libc allocation/string/search APIs.
- Integration role: Core associative container for kmod internals where keys are C strings and values are opaque pointers.
- Risks: Keys/values are not copied (lifetime owned by caller); fixed bucket count (no rehash) can degrade performance under skew/collisions; behavior depends on `align_power2(n_buckets)` assumptions.
- Study notes: Bucket arrays are kept lexicographically sorted, enabling binary search but making insert/delete O(bucket-size).

## `sources/base-system/kmod/shared/hash.h`
- Purpose: Public opaque hash API + iterator struct.
- Important symbols/config: `hash_new/free/add/add_unique/del/find/get_count`, `struct hash_iter`, `hash_iter_next`.
- Dependencies: `<stdbool.h>`.
- Integration role: Interface boundary hiding implementation details except iterator cursor state.
- Risks: Iteration validity under concurrent mutation is not documented; caller must treat returned key/value lifetimes as external.
- Study notes: `hash_iter.entry` uses unsigned type but is initialized with `-1` in impl to start before first element.

## `sources/base-system/kmod/shared/macro.h`
- Purpose: Common compile-time checks, container/array helpers, attribute wrappers, unique-name macros, cleanup helpers.
- Important symbols/config: `assert_cc`, `container_of`, `ARRAY_SIZE`, `STRINGIFY/CONCATENATE`, `UNIQ/UNIQ_T`, `_cleanup_`, `_cleanup_free_`, `noreturn` compatibility.
- Dependencies: `<stddef.h>` plus compiler extensions (`typeof`, statement expressions, GCC attributes).
- Integration role: Foundational header used throughout shared code for safety and portability macros.
- Risks: Heavy GNU-extension reliance reduces strict portability; `freep()` assumes `free` declaration available via include chain.
- Study notes: `container_of` includes type-check trick (`check_types_match`) to catch mismatches at compile time.

## `sources/base-system/kmod/shared/missing.h`
- Purpose: Compatibility shims for missing libc/kernel declarations (`finit_module`, `basename`, module-init flags).
- Important symbols/config: `MODULE_INIT_*` constants, fallback `finit_module()` syscall wrapper, fallback `basename()`.
- Dependencies: `unistd.h`, `sys/syscall.h`, conditional `<errno.h>`/`<string.h>`.
- Integration role: Keeps build/runtime working on systems lacking specific headers/declarations.
- Risks: If `__NR_finit_module` unavailable, wrapper always fails `ENOSYS`; local `basename` semantics may differ from platform variants.
- Study notes: Module-init flags are treated as stable UAPI constants.

## `sources/base-system/kmod/shared/strbuf.c`
- Purpose: Mutable byte/string buffer with amortized growth and optional migration from stack storage to heap.
- Important symbols/config: `BUF_STEP=128`, `buf_realloc()`, `strbuf_reserve_extra()`, push/pop/shrink/clear APIs, `strbuf_str()` null-termination behavior.
- Dependencies: `util.h` overflow helper, `<sys/param.h>` `MIN`, libc allocation/memory ops.
- Integration role: Shared builder utility for assembling strings or byte sequences incrementally.
- Risks: `strbuf_release()` does not reset fields (double-release misuse risk); correctness depends on maintaining internal capacity invariants before `strbuf_str()`.
- Study notes: Reserve logic rounds capacity to step boundaries and intentionally ensures spare room for trailing `'\0'`.

## `sources/base-system/kmod/shared/strbuf.h`
- Purpose: Public strbuf type/API plus stack-backed declaration macros.
- Important symbols/config: `struct strbuf`, `DECLARE_STRBUF`, `DECLARE_STRBUF_WITH_STACK`, `_cleanup_strbuf_`, push/pop helpers, `strbuf_used`.
- Dependencies: `macro.h` cleanup/assert macros, `<string.h>` for inline `strbuf_pushchars`.
- Integration role: Exposes ergonomic RAII-like usage patterns in C via cleanup attributes.
- Risks: Stack-backed buffers become invalid after function return; direct field mutation can break invariants.
- Study notes: `used` tracks byte count, not C-string length semantics.

## `sources/base-system/kmod/shared/tmpfile-util.c`
- Purpose: Atomic-ish temp-file workflow in a target directory (`open temp` -> `write` -> `rename publish` or `release`).
- Important symbols/config: `tmpfile_openat()`, `tmpfile_publish()`, `tmpfile_release()`, template `"/tmpfileXXXXXX"`.
- Dependencies: `shared/util.h` (`fd_lookup_path`), `shared/missing.h` (`basename`), POSIX file APIs (`mkstemp`, `fchmod`, `renameat`, `unlinkat`).
- Integration role: Safe file update helper to avoid partial writes to final targets.
- Risks: `dirfd` is stored, not duplicated; if caller closes/reuses fd, publish/release may act on wrong context; `tmpfile_release()` unconditionally `unlinkat()` (caller must ensure struct is valid/current).
- Study notes: Temp name copied as basename; publish clears state after successful rename.

## `sources/base-system/kmod/shared/tmpfile-util.h`
- Purpose: Public interface and state struct for temp-file publish flow.
- Important symbols/config: `struct tmpfile { tmpname, dirfd, fd }`, `_must_check_`/`_nonnull_` annotations.
- Dependencies: `<linux/limits.h>`, `<stdio.h>`, `shared/macro.h`.
- Integration role: Contract used by call sites implementing write-then-rename updates.
- Risks: API relies on caller lifecycle discipline (initialize/use/release exactly once per opened temp).
- Study notes: `tmpname` size tied to `PATH_MAX`, though only basename content is stored.

## `sources/base-system/kmod/shared/util.c`
- Purpose: Broad shared utility implementation: memory/string helpers, module-name/path normalization, robust read/write wrappers, wrapped-line reader, mkdir/path helpers, timing/backoff, dynamic symbol loading.
- Important symbols/config: `alias_normalize`, `underscores`, `modname_normalize`, `path_ends_with_kmod_ext`, `read_str_safe`/`write_str_safe`, `freadline_wrapped`, `mkdir_p`, `fd_lookup_path`, `now_msec/now_usec`, `get_backoff_delta_msec`, `dlsym_many`.
- Dependencies: `shared/util.h`, `shared/missing.h`, POSIX syscalls, `dlfcn`.
- Integration role: Central low-level support layer used across many kmod components.
- Risks: Numeric parsers (`read_str_long/ulong`) require trailing whitespace after number (plain EOF-terminated digits fail); `fd_lookup_path` returns raw `-1` on error (not `-errno`) unlike most helpers; some routines depend on GNU/POSIX extensions.
- Study notes: `freadline_wrapped` supports backslash-newline continuation; backoff logic doubles then clamps to remaining timeout.

## `sources/base-system/kmod/shared/util.h`
- Purpose: Shared utility declarations plus key macros for overflow checks, alignment-safe access, pointer transfer, and dynamic-symbol-loading patterns.
- Important symbols/config: `streq`, `path_is_absolute`, `align_power2`, `uadd*/umul* overflow` family, `get_unaligned/put_unaligned`, `TAKE_PTR`, `dlsym_many` + `DLSYM_ARG` + `DECLARE_SYM`.
- Dependencies: standard integer/types/time headers + `shared/macro.h`.
- Integration role: Common API/macro layer consumed by nearly all shared components.
- Risks: `align_power2(u)` has undefined/invalid behavior for small/invalid inputs (notably `u <= 1`); macros rely on GNU extensions and type-sensitive `_Generic` usage.
- Study notes: Overflow helpers are carefully specialized by type and compiler builtin availability; this is a core safety mechanism used by allocation code.

