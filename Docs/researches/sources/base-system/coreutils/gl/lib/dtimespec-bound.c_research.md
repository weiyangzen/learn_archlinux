# Research: sources/base-system/coreutils/gl/lib/dtimespec-bound.c

Source group: `group-001145-34de1edb6c84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/gl/lib/buffer-lcm.c`
- **Purpose:** Computes an I/O buffer size based on two block sizes, preferring their LCM but capped by `lcm_max`.
- **Important symbols/config:** `buffer_lcm(size_t a, size_t b, size_t lcm_max)`; fallback default `8 * 1024` when both sizes are 0.
- **Dependencies:** `buffer-lcm.h`, `config.h`; pure arithmetic, no syscalls.
- **Integration role:** Utility for copy/transform paths that touch two files/devices with possibly different block sizes.
- **Risks/study notes:** Overflow is explicitly guarded (`lcm / b == q`); behavior intentionally degrades to `a` or cap when LCM is too large.

### FILE: `sources/base-system/coreutils/gl/lib/buffer-lcm.h`
- **Purpose:** Declares `buffer_lcm`.
- **Important symbols/config:** `_GL_ATTRIBUTE_CONST` marks function as side-effect free and return depending only on args.
- **Dependencies:** `<stddef.h>` for `size_t`.
- **Integration role:** Public interface for shared buffer sizing logic.
- **Risks/study notes:** Caller must pass meaningful `lcm_max`; no runtime validation here.

### FILE: `sources/base-system/coreutils/gl/lib/cl-strtod.c`
- **Purpose:** Locale-aware float parsing with fallback to C locale, choosing the longer successful parse.
- **Important symbols/config:** Macro-templated for `double` and `long double` via `LONG`; exports `cl_strtod`/`cl_strtold`.
- **Dependencies:** `c-strtod.h`, libc `strtod/strtold`, `errno`.
- **Integration role:** Helps tools parse numeric text robustly across locale decimal differences.
- **Risks/study notes:** Tie breaks to current locale; preserves original `errno` when fallback parse is not preferred.

### FILE: `sources/base-system/coreutils/gl/lib/cl-strtod.h`
- **Purpose:** Declares locale-fallback parsing APIs.
- **Important symbols/config:** `cl_strtod`, `cl_strtold`; `_GL_ATTRIBUTE_NONNULL((1))`.
- **Dependencies:** Attribute macros from gnulib config chain.
- **Integration role:** Shared header for callers needing locale-tolerant parsing.
- **Risks/study notes:** `endptr` may be null; caller must check parse extent for strict validation.

### FILE: `sources/base-system/coreutils/gl/lib/cl-strtold.c`
- **Purpose:** Instantiates `cl-strtod.c` template for `long double`.
- **Important symbols/config:** `#define LONG 1` before including implementation.
- **Dependencies:** `cl-strtod.c` template design.
- **Integration role:** Avoids duplicated logic between double/long-double variants.
- **Risks/study notes:** Template include pattern can obscure symbol origins during debugging.

### FILE: `sources/base-system/coreutils/gl/lib/dtimespec-bound.c`
- **Purpose:** Emits external definition(s) for inline `dtimespec_bound`.
- **Important symbols/config:** `#define DTIMESPEC_BOUND_INLINE _GL_EXTERN_INLINE`.
- **Dependencies:** `dtimespec-bound.h`.
- **Integration role:** Standard gnulib inline/out-of-line split to satisfy linkers/ODR patterns.
- **Risks/study notes:** Correct include order (`config.h` first) is required by header contract.

### FILE: `sources/base-system/coreutils/gl/lib/dtimespec-bound.h`
- **Purpose:** Computes a conservative neighboring floating bound suitable for later `timespec` conversion.
- **Important symbols/config:** `dtimespec_bound(double c, int err)`; handles `ERANGE`+zero underflow with `DBL_TRUE_MIN`; uses Rump/Zimmermann/Boldo/Melquiond successor-step idea.
- **Dependencies:** `<errno.h>`, `<float.h>`, `<math.h>`, gnulib inline macros.
- **Integration role:** Numeric safety helper around parsed/computed times.
- **Risks/study notes:** Assumes round-to-even; intentionally avoids `nextafter`/`copysign` to avoid `-lm` linkage on GNU/Linux.

### FILE: `sources/base-system/coreutils/gl/lib/fadvise.c`
- **Purpose:** Wraps advisory file access pattern hints.
- **Important symbols/config:** `fdadvise`, `fadvise`; guarded by `HAVE_POSIX_FADVISE`.
- **Dependencies:** `fadvise.h`, `ignore-value.h`, `fileno`, `posix_fadvise`.
- **Integration role:** Optional I/O tuning without affecting correctness.
- **Risks/study notes:** Errors are intentionally ignored; behavior is best-effort only.

### FILE: `sources/base-system/coreutils/gl/lib/fadvise.h`
- **Purpose:** Defines portable advisory enum and function prototypes.
- **Important symbols/config:** `fadvice_t` maps to `POSIX_FADV_*` when available; otherwise local enum values.
- **Dependencies:** `<fcntl.h>`, `<stdio.h>`, `<sys/types.h>`, `HAVE_POSIX_FADVISE`.
- **Integration role:** API boundary so callers avoid direct dependence on platform constants.
- **Risks/study notes:** On non-POSIX-fadvise systems enum values are placeholders; passing to raw `posix_fadvise` outside guards is invalid.

### FILE: `sources/base-system/coreutils/gl/lib/fd-reopen.c`
- **Purpose:** Opens a file and ensures it ends up on a specific file descriptor.
- **Important symbols/config:** `fd_reopen(desired_fd, file, flags, mode)`; uses `open`, `dup2`, `close`, `errno` preservation.
- **Dependencies:** `fd-reopen.h`, `<fcntl.h>`, `unistd--.h`.
- **Integration role:** Common for redirecting stdin/stdout/stderr reliably.
- **Risks/study notes:** If `open` already returns desired fd, no `dup2`; otherwise temporary fd is always closed.

### FILE: `sources/base-system/coreutils/gl/lib/fd-reopen.h`
- **Purpose:** Declares descriptor-targeted reopen helper.
- **Important symbols/config:** `_GL_ATTRIBUTE_NONNULL()`, `mode_t` signature.
- **Dependencies:** `<sys/types.h>`.
- **Integration role:** Shared interface for fd rebinding in utilities.
- **Risks/study notes:** Caller must pass valid `flags`/`mode` semantics matching `open`.

### FILE: `sources/base-system/coreutils/gl/lib/heap.c`
- **Purpose:** Minimal max-heap for pointer items, supporting allocate/insert/pop.
- **Important symbols/config:** `struct heap` with 1-based array indexing; `heap_insert`, `heap_remove_top`; comparator callback.
- **Dependencies:** `heap.h`, `xalloc.h` (`xmalloc`, `xnmalloc`, `xpalloc`), `stdlib--.h`.
- **Integration role:** Lightweight priority structure used where full container library is unnecessary.
- **Risks/study notes:** Default comparator returns 0, effectively disabling ordering unless caller supplies one; no delete/decrease-key operations.

### FILE: `sources/base-system/coreutils/gl/lib/heap.h`
- **Purpose:** Heap API declarations and opaque type.
- **Important symbols/config:** `idx_t`-based sizing; allocation/deallocation attributes tied to `heap_free`.
- **Dependencies:** `idx.h`, `<stddef.h>`.
- **Integration role:** Public contract for barebones priority queue.
- **Risks/study notes:** API does not communicate heap ownership of stored items (caller-managed).

### FILE: `sources/base-system/coreutils/gl/lib/mbbuf.c`
- **Purpose:** Emits external definitions for inline multibyte buffering utilities.
- **Important symbols/config:** `#define MBBUF_INLINE _GL_EXTERN_INLINE`.
- **Dependencies:** `mbbuf.h`.
- **Integration role:** Link-time companion for inline-heavy header implementation.
- **Risks/study notes:** Correct `config.h` inclusion is required via header checks.

### FILE: `sources/base-system/coreutils/gl/lib/mbbuf.h`
- **Purpose:** Buffered byte-stream reader geared for multibyte character scanning and recovery from invalid sequences.
- **Important symbols/config:** `mbbuf_t`; `mbbuf_topup`, `mbbuf_fill`, `mbbuf_get_char`, `MBBUF_EOF`; requires buffer size `>= MCEL_LEN_MAX`.
- **Dependencies:** `mcel.h` (`mcel_scan`), `fseterr.h`, `idx.h`, `read/fileno/memmove`.
- **Integration role:** Shared parsing substrate for text utilities that must handle multibyte safely and incrementally.
- **Risks/study notes:** Uses `read` directly, so stdio `feof()` is not authoritative; invalid multibyte returns raw byte with error flag preserved.

### FILE: `sources/base-system/coreutils/gl/lib/rand-isaac.c`
- **Purpose:** Implements ISAAC/ISAAC64 PRNG core (`seed` and `refill`).
- **Important symbols/config:** `isaac_refill`, `isaac_seed`; macros `IF32`, `ISAAC_STEP`, `mix`, `ISAAC_MIX`; sanitizer suppression for intentional bit/alias patterns.
- **Dependencies:** `rand-isaac.h`, `<limits.h>`, `<string.h>`, config/alignment macros.
- **Integration role:** Internal PRNG backend when external random source is absent/unwanted.
- **Risks/study notes:** Security quality depends on seed entropy and ISAAC assumptions; code is macro-dense and architecture-sensitive.

### FILE: `sources/base-system/coreutils/gl/lib/rand-isaac.h`
- **Purpose:** Declares ISAAC types, constants, state, and API.
- **Important symbols/config:** `ISAAC_BITS_LOG` auto-select (32 vs 64 path), `ISAAC_WORDS_LOG=8`, `struct isaac_state`.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`.
- **Integration role:** Shared contract for RNG core and consumers (`randread`).
- **Risks/study notes:** Changing `ISAAC_WORDS_LOG` affects security/performance footprint; state member `m` must be seeded before `isaac_seed`.

### FILE: `sources/base-system/coreutils/gl/lib/randint.c`
- **Purpose:** Builds unbiased bounded integers from random bytes, with entropy carry-over buffering.
- **Important symbols/config:** `struct randint_source { source, randnum, randmax }`; `randint_genmax`, `randint_choose`.
- **Dependencies:** `randint.h`, `randread.h`, `xalloc.h`, `memset_explicit`.
- **Integration role:** Core abstraction for commands needing fair random choice over arbitrary range.
- **Risks/study notes:** Rejection-sampling branch is critical for uniformity; `choices` must be nonzero (enforced by API contract of `randint_choose`).

### FILE: `sources/base-system/coreutils/gl/lib/randint.h`
- **Purpose:** Declares random-integer API and `randint` type.
- **Important symbols/config:** `typedef uintmax_t randint`; `randint_genmax`; inline `randint_choose(s, choices)` => `genmax(choices-1)`.
- **Dependencies:** `<stdint.h>`, `randread.h`.
- **Integration role:** Front-door API for higher-level random modules (e.g., permutation generation).
- **Risks/study notes:** `choices == 0` is undefined usage for `randint_choose`.

### FILE: `sources/base-system/coreutils/gl/lib/randperm.c`
- **Purpose:** Generates first `h` elements of a random permutation of `0..n-1`, with sparse optimization for huge `n`.
- **Important symbols/config:** `randperm_bound`, `randperm_new`; dense `swap` vs hash-backed `sparse_swap`.
- **Dependencies:** `randperm.h`, `randint.h`, `hash.h`, `xalloc.h`, C23 `stdbit.h` / `stdckdint.h`.
- **Integration role:** Efficient sampling/shuffling primitive used by tools like `shuf`.
- **Risks/study notes:** Sparse mode trades speed for memory; internal `FIXME` notes frequent malloc churn in sparse swap path.

### FILE: `sources/base-system/coreutils/gl/lib/randperm.h`
- **Purpose:** Declares permutation APIs.
- **Important symbols/config:** `randperm_bound(size_t h, size_t n)`, `randperm_new(...)`.
- **Dependencies:** `randint.h`, `<stddef.h>`, `<stdlib.h>`.
- **Integration role:** Public interface for bounded entropy planning and sampled permutation generation.
- **Risks/study notes:** Caller owns returned array; returns `NULL` when `h==0`.

### FILE: `sources/base-system/coreutils/gl/lib/randread.c`
- **Purpose:** Unified random-byte source abstraction: from file stream or internal ISAAC seeded by `getrandom`.
- **Important symbols/config:** `struct randread_source`; `randread_new`, `randread`, `randread_free`; internal handlers and buffering.
- **Dependencies:** `rand-isaac.h`, `stdio-safer.h`, `getrandom(2)`, `error.h/gettext`, `xalloc.h`.
- **Integration role:** Base random provider for `randint` and any byte-level randomness consumers.
- **Risks/study notes:** Default handler exits on EOF/read error; when `bytes_bound==0`, source is forced to ISAAC mode; seed acquisition failure propagates via `errno`.

### FILE: `sources/base-system/coreutils/gl/lib/randread.h`
- **Purpose:** Declares random-byte source lifecycle and read APIs.
- **Important symbols/config:** Opaque `struct randread_source`; setter hooks for custom error handlers.
- **Dependencies:** `<stddef.h>`.
- **Integration role:** API boundary separating consumers from stream/PRNG details.
- **Risks/study notes:** Handler replacement must maintain recovery/termination semantics expected by callers.

### FILE: `sources/base-system/coreutils/gl/lib/root-dev-ino.c`
- **Purpose:** Captures device/inode pair for root directory `/`.
- **Important symbols/config:** `get_root_dev_ino(struct dev_ino *)`; uses `lstat("/")`.
- **Dependencies:** `root-dev-ino.h`, `<stdlib.h>`, system `stat`.
- **Integration role:** Used in preserve-root safety checks for recursive operations.
- **Risks/study notes:** Returns `NULL` on `lstat` failure; caller must branch before using data.

### FILE: `sources/base-system/coreutils/gl/lib/root-dev-ino.h`
- **Purpose:** Declares root dev/inode helper and macros for `--preserve-root` checks/warnings.
- **Important symbols/config:** `ROOT_DEV_INO_CHECK`, `ROOT_DEV_INO_WARN`.
- **Dependencies:** `dev-ino.h`, `same-inode.h`; warning macro assumes `error`, `_`, `quoteaf*`, `streq` are in scope.
- **Integration role:** Shared safety policy glue across recursive coreutils.
- **Risks/study notes:** Macro-style API is convenient but has hidden symbol dependencies at call sites.

### FILE: `sources/base-system/coreutils/gl/lib/skipchars.c`
- **Purpose:** Emits out-of-line forms for inline skip-character helpers.
- **Important symbols/config:** `#define SKIPCHARS_INLINE _GL_EXTERN_INLINE`.
- **Dependencies:** `<skipchars.h>`.
- **Integration role:** Supports linkability for inline utility functions.
- **Risks/study notes:** Thin wrapper only; behavior lives in header.

### FILE: `sources/base-system/coreutils/gl/lib/skipchars.h`
- **Purpose:** Scans and skips leading multibyte units matching or not matching a predicate.
- **Important symbols/config:** `skip_str_matching`, `skip_buf_matching`; predicate over `mcel_t`; `ok` toggles match polarity.
- **Dependencies:** `mcel.h`, gnulib inline macros.
- **Integration role:** Reusable lexical helper in parsers/tokenizers handling multibyte and encoding errors uniformly.
- **Risks/study notes:** Predicate is applied to `mcel` results including error cases; callers must define desired error treatment.

### FILE: `sources/base-system/coreutils/gl/lib/smack.h`
- **Purpose:** Conditional SMACK security-label wrapper API.
- **Important symbols/config:** Fallback stubs for `smack_new_label_from_self`, `smack_set_label_for_self`; `is_smack_enabled()`.
- **Dependencies:** `HAVE_SMACK`; optionally `<sys/smack.h>`; requires `MAYBE_UNUSED` and `bool` context.
- **Integration role:** Lets code compile and run on non-SMACK systems without ifdef spread.
- **Risks/study notes:** Stubbed functions return failure sentinel values; callers must treat `-1` as unsupported/error.

### FILE: `sources/base-system/coreutils/gl/lib/strintcmp.c`
- **Purpose:** Integer-string comparator front-end using shared numeric comparison engine.
- **Important symbols/config:** `strintcmp(a,b)` calls `numcompare(a,b, CHAR_MAX+1, CHAR_MAX+1)` to disable decimal/thousands behavior.
- **Dependencies:** `strnumcmp-in.h`, `<limits.h>`.
- **Integration role:** Fast overflow-free numeric ordering for integer text.
- **Risks/study notes:** Assumes decimal-point/thousands-sep outside `char` range means “none”.

### FILE: `sources/base-system/coreutils/gl/lib/strnumcmp-in.h`
- **Purpose:** Internal pure inline algorithms for comparing numeric strings without conversion.
- **Important symbols/config:** `fraccompare`, `numcompare`; handles sign, leading zeros, thousands separators, fractional parts.
- **Dependencies:** `strnumcmp.h`, `c-ctype.h`, `<stddef.h>`.
- **Integration role:** Shared core used by both `strintcmp` and `strnumcmp`.
- **Risks/study notes:** Locale-like semantics are caller-driven via explicit chars; algorithm is branch-heavy and sensitive to malformed input patterns.

### FILE: `sources/base-system/coreutils/gl/lib/strnumcmp.c`
- **Purpose:** Exposes external `strnumcmp` wrapper over internal `numcompare`.
- **Important symbols/config:** `strnumcmp(a,b,decimal_point,thousands_sep)`.
- **Dependencies:** `strnumcmp-in.h`.
- **Integration role:** Public API entry for generalized numeric-string comparison.
- **Risks/study notes:** Correctness depends on caller passing matching separator characters for input format.

### FILE: `sources/base-system/coreutils/gl/lib/strnumcmp.h`
- **Purpose:** Public declarations for integer and numeric string comparators.
- **Important symbols/config:** `strintcmp`, `strnumcmp` with `_GL_ATTRIBUTE_PURE`.
- **Dependencies:** gnulib attribute macros.
- **Integration role:** Shared header for sorting/comparison users.
- **Risks/study notes:** No runtime validation of argument encoding or separator plausibility.

### FILE: `sources/base-system/coreutils/gl/lib/targetdir.c`
- **Purpose:** Resolves a path intended as target directory into a dirfd suitable for `openat` workflows.
- **Important symbols/config:** `target_directory_operand(file, st)`; uses `O_PATH` if available else `O_SEARCH`; helper `must_be_working_directory`.
- **Dependencies:** `targetdir.h`, `<fcntl.h>`, `<sys/stat.h>`, `<unistd.h>`, `attribute.h`.
- **Integration role:** Common operand normalization for `mv/cp/install`-style destination-directory handling.
- **Risks/study notes:** Special return convention may be `-2` on failure when `AT_FDCWD == -1`; EACCES may be remapped to ENOTDIR for better diagnostics.

### FILE: `sources/base-system/coreutils/gl/lib/targetdir.h`
- **Purpose:** Declares target-directory dirfd resolver and success-check helper.
- **Important symbols/config:** `target_directory_operand`; inline `target_dirfd_valid(fd)`.
- **Dependencies:** `<fcntl.h>`, `<sys/stat.h>`, gnulib inline macros.
- **Integration role:** API contract for directory-operand parsing across tools.
- **Risks/study notes:** Callers must use `target_dirfd_valid` instead of plain `fd >= 0` due to `-2` convention.

### FILE: `sources/base-system/coreutils/gl/lib/xdectoimax.c`
- **Purpose:** Instantiates generic decimal-to-int converter for signed `intmax_t`.
- **Important symbols/config:** Macro remapping (`__xdectoint`, `__xnumtoint`, `__xstrtol`) then includes `xdectoint.c`.
- **Dependencies:** `xdectoint.c` template and `xstrtoimax`.
- **Integration role:** Avoids duplicate parsing/error code for signed and unsigned variants.
- **Risks/study notes:** Template inclusion can complicate symbol tracing in debuggers.

### FILE: `sources/base-system/coreutils/gl/lib/xdectoint.c`
- **Purpose:** Converts numeric strings with bounds/suffix handling; emits diagnostics and may exit on error.
- **Important symbols/config:** `__xnumtoint`, `__xdectoint`; flags `XTOINT_*` control quiet/range errno behavior.
- **Dependencies:** `xdectoint.h`, `xstrtol.h`, `error.h`, `quote.h`, `errno`.
- **Integration role:** Central strict numeric argument parsing backend for user-facing options.
- **Risks/study notes:** May terminate process via `error(...)`; callers choosing quiet flags must check `errno` and clamped return.

### FILE: `sources/base-system/coreutils/gl/lib/xdectoint.h`
- **Purpose:** Declares bounded conversion APIs for signed/unsigned max-width integers.
- **Important symbols/config:** `xdectoimax`, `xdectoumax`, `xnumtoimax`, `xnumtoumax`; enum flags for quiet/range policy.
- **Dependencies:** `<inttypes.h>`.
- **Integration role:** Shared parsing contract for CLI numeric options.
- **Risks/study notes:** Caller must choose flags carefully to distinguish caller-imposed range vs type overflow semantics.

### FILE: `sources/base-system/coreutils/gl/lib/xdectoumax.c`
- **Purpose:** Instantiates generic converter for unsigned `uintmax_t`.
- **Important symbols/config:** Macro remapping to `xdectoumax` / `xnumtoumax` / `xstrtoumax`.
- **Dependencies:** `xdectoint.c` template.
- **Integration role:** Unsigned companion to `xdectoimax`.
- **Risks/study notes:** Same template-maintenance caveats as signed instantiation.

### FILE: `sources/base-system/coreutils/gl/lib/xfts.c`
- **Purpose:** Safe wrapper around `fts_open` plus cycle-warning policy helper.
- **Important symbols/config:** `xfts_open` forces `FTS_CWDFD`; `cycle_warning_required` checks `FTS_PHYSICAL`/`FTS_COMFOLLOW` and level.
- **Dependencies:** `xfts.h`, `fts_.h`, `xalloc.h`, `assure.h`, `errno`.
- **Integration role:** Standard traversal setup/error handling for recursive filesystem utilities.
- **Risks/study notes:** `xfts_open` treats failure as fatal (OOM/invalid flags); policy helper encodes subtle symlink-cycle UX decisions.

### FILE: `sources/base-system/coreutils/gl/lib/xfts.h`
- **Purpose:** Declares traversal wrapper and cycle-warning predicate.
- **Important symbols/config:** `xfts_open`, `cycle_warning_required`; dealloc attribute ties `FTS*` to `fts_close`.
- **Dependencies:** `fts_.h`.
- **Integration role:** Interface used by recursive commands for consistent traversal behavior.
- **Risks/study notes:** `xfts_open` is non-null-returning by contract (fatal on error), so callers should not branch for null.

