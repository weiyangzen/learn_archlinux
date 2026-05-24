# Research: sources/base-system/glibc/include/file_change_detection.h

Source group: `group-002330-94ff2bffc32a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/include/aio.h`
- **Purpose:** Internal wrapper over `rt/aio.h` for libc-private AIO interfaces.
- **Key symbols/config:** `__aio_init`, compatibility flag `LIO_NO_INDIVIDUAL_EVENT`, `__aio_suspend_time64` gated by `__TIMESIZE`.
- **Integration/risk/study:** Bridges legacy/glibc-2.4 behavior and time64 split; callers must pick the right suspend entrypoint based on time ABI.

### `sources/base-system/glibc/include/aliases.h`
- **Purpose:** Internal aliases/NSS lookup declarations on top of `nss/aliases.h`.
- **Key symbols/config:** Reentrant internals (`__getaliasent_r`, `__getaliasbyname_r`) plus `__old_*` compatibility forms; NSS backend prototypes via `DECLARE_NSS_PROTOTYPES`.
- **Integration/risk/study:** Ties generic alias APIs to specific NSS modules (`files` here); ABI compatibility and hidden visibility matter.

### `sources/base-system/glibc/include/alloc_buffer.h`
- **Purpose:** Fixed-buffer sub-allocation utility for safe packing of variable-size data (notably NSS outputs).
- **Key symbols/config:** `struct alloc_buffer`, sticky-failure model, `alloc_buffer_alloc[_array]`, `alloc_buffer_copy_*`, compile-time assertions for type size/alignment.
- **Integration/risk/study:** Central overflow/align guard layer; misuse risk is forgetting final `alloc_buffer_has_failed` check or manual pointer math around `alloc_buffer_next`.

### `sources/base-system/glibc/include/alloca.h`
- **Purpose:** Internal `alloca` interface and accounting helpers.
- **Key symbols/config:** `__alloca` builtin mapping, cutoff helpers `__libc_use_alloca`/`__libc_alloca_cutoff`, `alloca_account` with optional stack-pointer tracking.
- **Integration/risk/study:** Used for stack-allocation policy decisions; risk is stack growth/overflow if cutoff logic bypassed.

### `sources/base-system/glibc/include/allocate_once.h`
- **Purpose:** Thread-safe one-time allocation/initialization helper without separate once-control object.
- **Key symbols/config:** Fast path `atomic_load_acquire`, slow path `__libc_allocate_once_slow`, customizable deallocator fallback to `free`.
- **Integration/risk/study:** Used for lazily initialized globals; correctness depends on callback exception/cancellation safety and acquire-release semantics.

### `sources/base-system/glibc/include/ar.h`
- **Purpose:** Thin internal include forwarding to `misc/ar.h`.
- **Key symbols/config:** None added.
- **Integration/risk/study:** Acts as include-path normalization only.

### `sources/base-system/glibc/include/argp-fmtstream.h`
- **Purpose:** Forwarder to `argp/argp-fmtstream.h`.
- **Key symbols/config:** None added.
- **Integration/risk/study:** No extra internal behavior here.

### `sources/base-system/glibc/include/argp.h`
- **Purpose:** Internal argp wrapper with hidden/internal reporting hooks.
- **Key symbols/config:** `__argp_error_internal`, `__argp_failure_internal`; hidden aliases for core argp entrypoints.
- **Integration/risk/study:** Supports libc-internal error-mode control while reusing public argp surface.

### `sources/base-system/glibc/include/argz.h`
- **Purpose:** Internal `argz` declarations over `string/argz.h`.
- **Key symbols/config:** Hidden `__argz_*` mutators and helpers; hidden proto exposure for iteration/stringify/count.
- **Integration/risk/study:** Used by components building null-separated vectors; risk is buffer length bookkeeping errors.

### `sources/base-system/glibc/include/array_length.h`
- **Purpose:** Safer compile-time array utility macros.
- **Key symbols/config:** `array_length`, `array_end`, `array_foreach`, `array_foreach_const` with `_Static_assert` to reject pointers.
- **Integration/risk/study:** Prevents common pointer-vs-array bugs; requires compile-time array objects.

### `sources/base-system/glibc/include/assert.h`
- **Purpose:** Internal assert declarations and libc/rtld redirection.
- **Key symbols/config:** `__assert_fail`, `__assert_perror_fail`, hidden base implementation `__assert_fail_base`; `IS_IN(libc)` remaps to `__libc_assert_fail`.
- **Integration/risk/study:** Keeps assertion path usable inside early/low-level runtime contexts (e.g., without stdio).

### `sources/base-system/glibc/include/assure.h`
- **Purpose:** Runtime assertion-like macros (`affirm`, `assure`) tuned for debug vs NDEBUG behavior.
- **Key symbols/config:** `affirm` uses `assume` in NDEBUG; `assure` compiles expression but elides runtime check in NDEBUG.
- **Integration/risk/study:** Balances optimization and typo/warning detection; side-effectful expressions in `affirm` under NDEBUG are dangerous.

### `sources/base-system/glibc/include/atomic.h`
- **Purpose:** Core internal atomic macro layer (legacy and C11-style wrappers).
- **Key symbols/config:** CAS helpers, fetch ops by MO, barriers, lock-free size checks (`__atomic_check_size`), utility macros like `atomic_decrement_if_positive`.
- **Integration/risk/study:** Foundational for concurrency across libc/rtld; key risk is subtle MO misuse and target lock-free assumptions (`HAVE_64B_ATOMICS`).

### `sources/base-system/glibc/include/atomic_wide_counter.h`
- **Purpose:** Monotonic wide counter abstraction (>=62 bits) with 64-bit atomic and fallback paths.
- **Key symbols/config:** `__atomic_wide_counter_*` load/add/fetch APIs; split implementation by `HAVE_64B_ATOMICS`.
- **Integration/risk/study:** Used for counters that must not wrap quickly; fallback path relies on helper functions + fences.

### `sources/base-system/glibc/include/byteswap.h`
- **Purpose:** Forwarder to `string/byteswap.h`.
- **Key symbols/config:** None added.
- **Integration/risk/study:** Include indirection only.

### `sources/base-system/glibc/include/clone_internal.h`
- **Purpose:** Internal process/thread creation API around `clone3` with fallback handling.
- **Key symbols/config:** `__clone3`, `__clone_internal`, sticky ENOSYS probe (`__clone3_internal`), fallback translator, `__clone_pidfd_supported`.
- **Integration/risk/study:** Critical syscall abstraction layer; stack alignment and argument validity are explicit caller responsibilities.

### `sources/base-system/glibc/include/complex.h`
- **Purpose:** Internal complex-math kernel entrypoints.
- **Key symbols/config:** `__kernel_casinh*` family, float/double/long double and optional distinct float128 variants.
- **Integration/risk/study:** Used by higher-level libm complex functions; finite/nonzero preconditions are documented.

### `sources/base-system/glibc/include/cpio.h`
- **Purpose:** Forwarder to `posix/cpio.h`.
- **Key symbols/config:** None added.
- **Integration/risk/study:** Include wrapper only.

### `sources/base-system/glibc/include/ctype.h`
- **Purpose:** Internal ctype glue and optimized locale-aware accessors.
- **Key symbols/config:** `__ctype_init`, TLS caches (`__libc_tsd_CTYPE_*`), inline `__ctype_*_loc`, libc-internal `isdigit` macro fast-path.
- **Integration/risk/study:** Performance-critical and locale-sensitive; TLS cache correctness is key for thread-local locale behavior.

### `sources/base-system/glibc/include/des.h`
- **Purpose:** Forwarder to RPC DES header.
- **Key symbols/config:** None added.
- **Integration/risk/study:** Legacy RPC include path wrapper.

### `sources/base-system/glibc/include/dirent.h`
- **Purpose:** Internal directory API declarations beyond public `dirent`.
- **Key symbols/config:** Hidden `__opendir*`, `__readdir*`, `__getdents*`, scandir tails/cancel handlers, `__alloc_dir`.
- **Integration/risk/study:** Integrates POSIX layer with Linux syscalls and cancellation behavior; dual 32/64 dirent paths can be easy to mis-handle.

### `sources/base-system/glibc/include/dlfcn.h`
- **Purpose:** Internal dynamic-loader/libdl interface contract.
- **Key symbols/config:** Internal RTLD flags (`__RTLD_*`), libc dl wrappers (`__libc_dlopen_mode` etc.), low-level `_dl_*` lookup/close/error helpers, `dlfcn_hook`.
- **Integration/risk/study:** Central boundary between libc and rtld; incorrect mode/namespace handling can cause hard-to-debug symbol or lifecycle issues.

### `sources/base-system/glibc/include/dso_handle.h`
- **Purpose:** Declaration of hidden `__dso_handle`.
- **Key symbols/config:** `__dso_handle` visibility-hidden symbol.
- **Integration/risk/study:** Used for C++ destructor registration and DSO identity.

### `sources/base-system/glibc/include/elf.h`
- **Purpose:** Internal ELF helpers supplementing public `<elf.h>`.
- **Key symbols/config:** Note offset macros, `DL_ADDRESS_WITHOUT_RELOC`, supported `DT_1` mask.
- **Integration/risk/study:** Used heavily by loader/linker code; relocation-avoidance macro is subtle and architecture/toolchain-sensitive.

### `sources/base-system/glibc/include/endian.h`
- **Purpose:** Internal endian/floating-word-order convenience macros.
- **Key symbols/config:** `BIG_ENDI`/`LITTLE_ENDI`, `HIGH_HALF`/`LOW_HALF` under `_LIBC`.
- **Integration/risk/study:** Mostly low-level numeric layout helpers.

### `sources/base-system/glibc/include/envz.h`
- **Purpose:** Internal wrapper for `envz`.
- **Key symbols/config:** hidden proto for `envz_entry`, `envz_remove`.
- **Integration/risk/study:** Minimal internal exposure for envz operations.

### `sources/base-system/glibc/include/err.h`
- **Purpose:** Internal err/warn reporting helpers.
- **Key symbols/config:** `__vwarnx_internal`, `__vwarn_internal`, hidden long-double-aware prototypes for `warn*`/`err*`.
- **Integration/risk/study:** Supports consistent diagnostics formatting/mode handling.

### `sources/base-system/glibc/include/errno.h`
- **Purpose:** Internal `errno` plumbing across libc and rtld.
- **Key symbols/config:** `RTLD_PRIVATE_ERRNO` branch, `errno` macro remaps (`rtld_errno`, `__libc_errno`), hidden `__errno_location`.
- **Integration/risk/study:** Very sensitive to build context (`IS_IN`); wrong mapping breaks thread-safety or loader isolation.

### `sources/base-system/glibc/include/error.h`
- **Purpose:** Internal declarations for GNU `error(3)` backends.
- **Key symbols/config:** `__error_internal`, `__error_at_line_internal` with mode flags and `va_list`.
- **Integration/risk/study:** Shared formatting/status behavior for user-facing error helpers.

### `sources/base-system/glibc/include/execinfo.h`
- **Purpose:** Internal backtrace API declarations.
- **Key symbols/config:** `__backtrace`, `__backtrace_symbols`, `__backtrace_symbols_fd` (hidden where needed).
- **Integration/risk/study:** Used by diagnostics/debug features; symbolization may pull in loader/dl dependencies.

### `sources/base-system/glibc/include/fcntl.h`
- **Purpose:** Internal file-open/fcntl syscall wrappers.
- **Key symbols/config:** `__open*`, `__openat*`, `__libc_open*`, `__libc_fcntl*`, fortify `_2` variants, `__have_atfcts`.
- **Integration/risk/study:** Core I/O plumbing with cancellation/64-bit variants; wrong variant selection affects ABI and large-file semantics.

### `sources/base-system/glibc/include/features-time64.h`
- **Purpose:** Internal passthrough to next `features-time64.h`.
- **Key symbols/config:** `#include_next`.
- **Integration/risk/study:** Include-order shim for time64 feature logic.

### `sources/base-system/glibc/include/features.h`
- **Purpose:** Master feature-test macro policy header.
- **Key symbols/config:** Derives `__USE_*`, `__GLIBC_USE_*`, POSIX/XOPEN level mapping, `_FORTIFY_SOURCE` levels, glibc version macros (`2.43`).
- **Integration/risk/study:** Global compile-time behavior switchboard; misconfigured feature macros can silently change API visibility/ABI expectations.

### `sources/base-system/glibc/include/fenv.h`
- **Purpose:** Internal floating-point environment interfaces and fallback logic.
- **Key symbols/config:** hidden `__fe*` APIs, rounding-mode capability macros, `struct rm_ctx`, trivial inline fallbacks when exceptions/rounding unsupported.
- **Integration/risk/study:** Ensures portable behavior across FP-capability variance; callers must not assume exceptions/rounding modes exist.

### `sources/base-system/glibc/include/file_change_detection.h`
- **Purpose:** File-version change tracking helper using stat fields.
- **Key symbols/config:** `struct file_change_detection` (`size`, inode, mtime/ctime), compare/extract/query helpers.
- **Integration/risk/study:** Used for cache invalidation/reload checks; timestamp granularity and benign-error handling semantics are important.

### `sources/base-system/glibc/include/filename.h`
- **Purpose:** Cross-platform filename/path classification macros.
- **Key symbols/config:** `ISSLASH`, `HAS_DEVICE`, `IS_ABSOLUTE_FILE_NAME`, etc., with Windows-like vs Unix branches.
- **Integration/risk/study:** Useful in portability layers; macro semantics differ significantly by platform (notably drive-relative paths).

### `sources/base-system/glibc/include/flexmember.h`
- **Purpose:** Safe sizing macros for structs with flexible array members.
- **Key symbols/config:** `FLEXALIGNOF`, `FLEXSIZEOF`, `FLEXNSIZEOF`.
- **Integration/risk/study:** Prevents under-allocation/alignment bugs; assumes caller includes proper config setup in non-libc builds.

### `sources/base-system/glibc/include/float.h`
- **Purpose:** Internal `float.h` wrapper adding TS 18661 `_FloatN/_FloatNx` constants when compiler lacks them.
- **Key symbols/config:** conditional `FLT128_*`, `FLT32*`, `FLT64*`, `FLT64X*` macro supplementation by compiler/version and `__GLIBC_USE`.
- **Integration/risk/study:** Smooths compiler capability gaps; careful gating avoids duplicate/wrong definitions.

### `sources/base-system/glibc/include/fmtmsg.h`
- **Purpose:** Forwarder to `stdlib/fmtmsg.h`.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include shim only.

### `sources/base-system/glibc/include/fnmatch.h`
- **Purpose:** Internal wrapper for `fnmatch`.
- **Key symbols/config:** hidden proto for `fnmatch`.
- **Integration/risk/study:** Minimal but useful for PLT bypass inside libc.

### `sources/base-system/glibc/include/fpu_control.h`
- **Purpose:** Internal hook for startup FPU control-word setup.
- **Key symbols/config:** `__setfpucw`.
- **Integration/risk/study:** Early-init low-level path; architecture-specific side effects.

### `sources/base-system/glibc/include/fstab.h`
- **Purpose:** Forwarder to `misc/fstab.h`.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include normalization.

### `sources/base-system/glibc/include/fts.h`
- **Purpose:** Internal `fts` wrapper adding time64-compat structure types when `__TIMESIZE != 64`.
- **Key symbols/config:** `FTS64_TIME64`, `_ftsent64_time64` layout.
- **Integration/risk/study:** Time ABI transition support; struct-layout compatibility is critical.

### `sources/base-system/glibc/include/ftw.h`
- **Purpose:** Internal `ftw/nftw` time64 compatibility declarations.
- **Key symbols/config:** callback typedefs using `__stat64_t64`, `__ftw64_time64`, `__nftw64_time64`.
- **Integration/risk/study:** Needed for non-64-bit-timesize builds; callback type mismatch is a common pitfall.

### `sources/base-system/glibc/include/gconv.h`
- **Purpose:** Forwarder to iconv conversion internals.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include path wrapper.

### `sources/base-system/glibc/include/getopt.h`
- **Purpose:** Forwarder to `posix/getopt.h`.
- **Key symbols/config:** None.
- **Integration/risk/study:** No extra internals here.

### `sources/base-system/glibc/include/getopt_int.h`
- **Purpose:** Forwarder to internal getopt interfaces.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include shim.

### `sources/base-system/glibc/include/glob.h`
- **Purpose:** Internal glob wrapper with hidden symbols and time64 shims.
- **Key symbols/config:** hidden `glob*` APIs, `glob64_time64_t` and `__glob64_time64` when needed.
- **Integration/risk/study:** Bridges glob logic with dir/stat callbacks under time64 migration constraints.

### `sources/base-system/glibc/include/gmp.h`
- **Purpose:** Internal GMP/multi-precision float conversion helpers.
- **Key symbols/config:** `__mpn_extract_*` and `__mpn_construct_*` for double/long double/optional float128.
- **Integration/risk/study:** Supports strtod/printf-like numeric conversions; precision and sign/exponent handling are delicate.

### `sources/base-system/glibc/include/gnu-versions.h`
- **Purpose:** Interface version macros for shared gnulib/libc code copies.
- **Key symbols/config:** `_GNU_*_INTERFACE_VERSION` constants (obstack/regex/glob/getopt).
- **Integration/risk/study:** Controls code elision in external packages; changing values implies major ABI coordination.

### `sources/base-system/glibc/include/grp-merge.h`
- **Purpose:** Wrapper for group-entry merge helpers.
- **Key symbols/config:** hidden `__copy_grp`, `__merge_grp`.
- **Integration/risk/study:** NSS/group aggregation internals.

### `sources/base-system/glibc/include/grp.h`
- **Purpose:** Internal group/NSS interfaces.
- **Key symbols/config:** reentrant and old-ABI lookup funcs, `setgroups` hidden proto, per-service NSS prototypes.
- **Integration/risk/study:** Central for `/etc/group` + NSS backends; compatibility entrypoints and buffer discipline are key.

### `sources/base-system/glibc/include/gshadow.h`
- **Purpose:** Internal shadow-group parser helpers.
- **Key symbols/config:** `__fgetsgent_r`, `__sgetsgent_r`.
- **Integration/risk/study:** Reentrant parsing path; caller-provided buffer correctness required.

### `sources/base-system/glibc/include/hash.h`
- **Purpose:** Generic hash-table API (glibc-internalized gnulib module).
- **Key symbols/config:** `Hash_table`, tuning struct, lookup/iteration/insertion/removal APIs, optional symbol remapping under `_LIBC`.
- **Integration/risk/study:** Widely reusable container; important invariants around mutation during iteration and tuning correctness.

### `sources/base-system/glibc/include/iconv.h`
- **Purpose:** Forwarder to iconv public/internal header.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include wrapper only.

### `sources/base-system/glibc/include/idx.h`
- **Purpose:** Defines `idx_t` as signed size/index type (`ptrdiff_t`) with rationale.
- **Key symbols/config:** `typedef idx_t`, `IDX_MAX`.
- **Integration/risk/study:** Promotes signed-overflow detectability and less surprising comparisons vs unsigned `size_t`.

### `sources/base-system/glibc/include/ifaddrs.h`
- **Purpose:** Internal interfaces around network interface address enumeration.
- **Key symbols/config:** hidden `getifaddrs/freeifaddrs` wrappers, IPv6 address metadata struct `in6addrinfo`, policy checks (`__check_pf`, `__check_native`).
- **Integration/risk/study:** Used by resolver/network preference logic; memory ownership of auxiliary `in6ai` data matters.

### `sources/base-system/glibc/include/ifreq.h`
- **Purpose:** Internal helpers for iterating `ifreq` arrays.
- **Key symbols/config:** inline `__if_nextreq` handling variable `sa_len`; `__ifreq` collector.
- **Integration/risk/study:** Socket-ioctl structure walking can be ABI-fragile across platforms.

### `sources/base-system/glibc/include/ifunc-impl-list.h`
- **Purpose:** Support structure/macros for exposing selectable IFUNC implementations.
- **Key symbols/config:** `struct libc_ifunc_impl`, `IFUNC_IMPL_ADD`, `IFUNC_IMPL`, `__libc_ifunc_impl_list`.
- **Integration/risk/study:** Used for CPU-feature implementation reporting/testing; must keep function-name matching and usability checks accurate.

### `sources/base-system/glibc/include/inline-hashtab.h`
- **Purpose:** Small fully-inline open-addressing hash table (rtld-oriented).
- **Key symbols/config:** `struct hashtab`, create/delete/expand/find-slot routines; depends on `_dl_higher_prime_number` and `__rtld_free`.
- **Integration/risk/study:** Optimized for loader internals; no deletion tombstone complexity, but memory-allocation source tracking is subtle.

### `sources/base-system/glibc/include/intprops-internal.h`
- **Purpose:** Internal integer-property and overflow-detection machinery.
- **Key symbols/config:** signedness/width/min-max macros, builtin feature probes, portable fallback wrap/overflow macros.
- **Integration/risk/study:** Foundation for safe arithmetic macros; assumes two’s-complement without padding bits.

### `sources/base-system/glibc/include/intprops.h`
- **Purpose:** Public-facing macro layer built on `intprops-internal.h`.
- **Key symbols/config:** type/range macros (`TYPE_*`, `INT_*_OVERFLOW`, `INT_*_WRAPV`, `INT_*_OK`).
- **Integration/risk/study:** Used pervasively for overflow-safe arithmetic; arguments should be side-effect free.

### `sources/base-system/glibc/include/inttypes.h`
- **Purpose:** Forwarder to `stdlib/inttypes.h`.
- **Key symbols/config:** None.
- **Integration/risk/study:** Wrapper only.

### `sources/base-system/glibc/include/langinfo.h`
- **Purpose:** Internal language info wrapper.
- **Key symbols/config:** hidden `nl_langinfo`, internal `__nl_langinfo_l`.
- **Integration/risk/study:** Locale query internals for libc users.

### `sources/base-system/glibc/include/lastlog.h`
- **Purpose:** Forwarder to login `lastlog` definitions.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include shim.

### `sources/base-system/glibc/include/libc-diag.h`
- **Purpose:** Compiler diagnostic-control and ignore-value utility macros.
- **Key symbols/config:** `DIAG_PUSH/POP`, GCC/Clang-specific ignore macros, `ignore_value`.
- **Integration/risk/study:** Enables localized warning suppression policy; should be used sparingly with comments.

### `sources/base-system/glibc/include/libc-internal.h`
- **Purpose:** Misc internal libc-wide prototypes/state not fitting elsewhere.
- **Key symbols/config:** `__profile_frequency`, `__libc_freeres`, `__libc_thread_freeres`, `__init_misc`, `__libc_initial`.
- **Integration/risk/study:** Cross-cutting lifecycle hooks for profiling/init/resource cleanup.

### `sources/base-system/glibc/include/libc-misc.h`
- **Purpose:** Shared misc build/test attributes (loop/libcall and stack-protector inhibition).
- **Key symbols/config:** `inhibit_loop_to_libcall`, `inhibit_stack_protector`, test variants gated by config macros and module context.
- **Integration/risk/study:** Supports sensitive low-level codegen requirements; misapplication can reduce hardening.

### `sources/base-system/glibc/include/libc-pointer-arith.h`
- **Purpose:** Pointer/integer arithmetic and alignment helper macros.
- **Key symbols/config:** pointer-type detection/casts, `ALIGN_{UP,DOWN}`, `PTR_ALIGN_*`, `PTR_IS_ALIGNED`, `PTR_DIFF`.
- **Integration/risk/study:** Used in loaders/memory code; beware side effects in macro args (`ALIGN_UP` comment notes this).

### `sources/base-system/glibc/include/libc-symbols.h`
- **Purpose:** Core internal macro framework for module detection, hidden/weak/strong aliases, visibility, IFUNC plumbing.
- **Key symbols/config:** `IS_IN`, `_ISOMAC`, `libc_hidden_proto/def`, `hidden_*`, `symbol_version`, IFUNC macros, diagnostic/build policy guards.
- **Integration/risk/study:** One of the most critical infrastructure headers; mistakes here impact symbol binding, ABI, and build correctness across all libc components.

### `sources/base-system/glibc/include/libgen.h`
- **Purpose:** Forwarder to `misc/libgen.h`.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include wrapper.

### `sources/base-system/glibc/include/libintl.h`
- **Purpose:** Internal gettext/libintl wrapper and translation-marking macros.
- **Key symbols/config:** `__d[c]gettext` family, domain binding APIs, `_` and `N_` macro definitions using `_libc_intl_domainname`.
- **Integration/risk/study:** Central i18n extraction/runtime translation path; note distinction between marking (`N_`) and runtime translation (`_`).

### `sources/base-system/glibc/include/limits.h`
- **Purpose:** Internal libc `limits.h` wrapper/completion over compiler headers.
- **Key symbols/config:** defines `MB_LEN_MAX`, fallback integer limits, fills missing C23 width/bool macros, includes POSIX/XOPEN limit supplements.
- **Integration/risk/study:** Harmonizes compiler and libc expectations; feature-gated macros influence exposed constants.

### `sources/base-system/glibc/include/link.h`
- **Purpose:** Private dynamic-linker `link_map` and related runtime-linking internals.
- **Key symbols/config:** private `struct link_map` with extensive loader state, scope/search structures, audit hooks, `_r_debug_extended`, `__dl_iterate_phdr`.
- **Integration/risk/study:** Highly sensitive rtld ABI-internal contract; field semantics and concurrency comments are critical for loader correctness.

### `sources/base-system/glibc/include/list.h`
- **Purpose:** Internal doubly-linked-list utilities (Linux-kernel-style API).
- **Key symbols/config:** `LIST_HEAD`, `INIT_LIST_HEAD`, `list_add/del/splice`, traversal macros, `list_entry`.
- **Integration/risk/study:** Simple foundational container; concurrent usage needs external synchronization despite one write barrier in `list_add`.

### `sources/base-system/glibc/include/list_t.h`
- **Purpose:** Base list node type definition.
- **Key symbols/config:** `typedef struct list_head { next, prev; } list_t`.
- **Integration/risk/study:** Shared primitive included by list helpers and consumers.

### `sources/base-system/glibc/include/locale.h`
- **Purpose:** Internal locale wrapper with private globals/helpers.
- **Key symbols/config:** hidden `setlocale`/`__uselocale`, `__LC_LAST`, `_nl_C_locobj`, `_nl_locale_file_list`, `__current_locale_name`.
- **Integration/risk/study:** Coordinates libc locale core state; `__LC_LAST` must track category additions.

### `sources/base-system/glibc/include/loop_unroll.h`
- **Purpose:** Macro-based explicit loop-unroll facility (up to 8 iterations).
- **Key symbols/config:** `UNROLL_REPEAT`, `UNROLL_REPEAT_UPDATE`, expansion chain macros.
- **Integration/risk/study:** Used when compiler unrolling is insufficient/unreliable; macro-heavy style risks readability and argument-side-effect bugs.

### `sources/base-system/glibc/include/malloc.h`
- **Purpose:** Internal malloc wrapper plus rtld malloc inclusion.
- **Key symbols/config:** includes `rtld-malloc.h`, forward `struct malloc_state`/`mstate`.
- **Integration/risk/study:** Bridges allocator internals with loader-specific allocation path.

### `sources/base-system/glibc/include/math-narrow-eval.h`
- **Purpose:** Macro to force narrowing of FP expressions to semantic type under excess-precision environments.
- **Key symbols/config:** `math_narrow_eval`, `FLT_EVAL_METHOD`-dependent behavior with asm memory clobber trick.
- **Integration/risk/study:** Helps stabilize libm semantics across evaluation modes; double-rounding can still occur.

### `sources/base-system/glibc/include/math.h`
- **Purpose:** Large internal math wrapper extending public `<math.h>` with hidden symbols, redirects, bit-level helpers, and IFUNC-adjacent declarations.
- **Key symbols/config:** hidden `__finite/__isnan/...`, `__issignaling*` inlines, `GET_FLOAT_WORD`/`SET_FLOAT_WORD`, internal redirect macros `MATH_REDIRECT`.
- **Integration/risk/study:** Performance and ABI critical for libc/libm; extensive conditional logic for long double/float128 variants requires careful build-context tracking.

### `sources/base-system/glibc/include/mcheck.h`
- **Purpose:** Forwarder to malloc checking APIs.
- **Key symbols/config:** None beyond include.
- **Integration/risk/study:** Placeholder internal wrapper.

### `sources/base-system/glibc/include/memory.h`
- **Purpose:** Forwarder to `string/memory.h`.
- **Key symbols/config:** None.
- **Integration/risk/study:** Include shim.

### `sources/base-system/glibc/include/mntent.h`
- **Purpose:** Internal mount-entry API wrappers.
- **Key symbols/config:** `__setmntent`, `__getmntent_r`, `__addmntent`, `__endmntent`, `__hasmntopt` with hidden protos.
- **Integration/risk/study:** libc-private mount table parsing interface.

### `sources/base-system/glibc/include/monetary.h`
- **Purpose:** Monetary formatting wrapper with internal varargs backend.
- **Key symbols/config:** `__vstrfmon_l_internal`, flags `STRFMON_LDBL_IS_DBL` and `STRFMON_LDBL_USES_FLOAT128`; GCC workaround note.
- **Integration/risk/study:** Handles long-double ABI format differences in locale-aware formatting.

### `sources/base-system/glibc/include/mqueue.h`
- **Purpose:** Internal POSIX message-queue wrappers, including time64 split.
- **Key symbols/config:** hidden `__mq_timedreceive/__mq_timedsend`, fork subprocess notifier `__mq_notify_fork_subprocess`, `__mq_*_time64` aliases or externs per `__TIMESIZE`.
- **Integration/risk/study:** Integrates mq APIs with cancellation/fork/time ABI handling; timeout struct variant mismatches are key risk.

