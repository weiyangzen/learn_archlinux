# Research: sources/desktop/glib/glib/grcboxprivate.h

Source group: `group-009841-597d920c0e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/grcbox.c`
- **Purpose:** Implements boxed heap allocations with hidden reference-count metadata (`GRcBox`/`GArcBox`) and public non-atomic `g_rc_box_*` lifecycle functions.
- **Important symbols/config:** `g_rc_box_alloc_full()`, `G_RC_BOX()`, `ALIGN_STRUCT()`, `STRUCT_ALIGNMENT`, `G_BOX_MAGIC`, `private_offset`/`mem_size` header fields, `ENABLE_VALGRIND` special allocation path.
- **Dependencies:** `grcboxprivate.h` (layout/contracts), `grefcount.h` (refcount ops), `gmessages.h`/`gtestutils.h` (runtime checks), `glib_trace.h` (trace hooks), optional Valgrind API.
- **Integration role:** Core storage primitive behind `g_rc_box_*` API; returns user pointer while preserving hidden header for acquire/release/get_size.
- **Risks:** Passing non-rc memory into acquire/release is UB in release builds (magic checks compiled out); non-atomic path is thread-unsafe; clear callback must match payload semantics; alignment/overflow correctness is critical.
- **Study notes:** Memory layout intentionally pads before header for alignment; free uses `private_offset` to recover original malloc pointer; Valgrind mode stores extra tail pointer to model over-allocation.

### `sources/desktop/glib/glib/grcbox.h`
- **Purpose:** Public API surface for refcounted opaque memory blocks (`g_rc_box_*` and `g_atomic_rc_box_*`).
- **Important symbols/config:** Allocation/acquire/release/get_size declarations (since 2.58), convenience macros `g_rc_box_new/new0` and atomic variants, `glib_typeof` wrappers for typed acquire/dup.
- **Dependencies:** `gmem.h`, `glib-typeof.h`, GLib availability/export macros.
- **Integration role:** Stable user-facing contract consumed via `<glib.h>`; bridges low-level storage to typed C usage.
- **Risks:** Macro/function name shadowing requires the `(g_rc_box_acquire)` style in implementation; typed macros improve assignment safety but do not enforce provenance (pointer must still be rc-box allocated).
- **Study notes:** Header exposes both atomic and non-atomic variants; include guard enforces umbrella include discipline.

### `sources/desktop/glib/glib/grcboxprivate.h`
- **Purpose:** Private internal definitions for rc-box header structs and allocation helper prototype.
- **Important symbols/config:** `GRcBox`, `GArcBox`, `G_BOX_MAGIC`, `STRUCT_ALIGNMENT`, `G_RC_BOX_SIZE`, `G_ARC_BOX_SIZE`, `g_rc_box_alloc_full()`.
- **Dependencies:** `gtypes.h`, public `grcbox.h`.
- **Integration role:** Shared internal ABI between rc-box implementation files; ensures atomic and non-atomic header size parity via `G_STATIC_ASSERT`.
- **Risks:** Any layout change can break pointer arithmetic in alloc/free/acquire paths.
- **Study notes:** Size equality of `GRcBox` and `GArcBox` is a hard invariant used by allocation code paths.

### `sources/desktop/glib/glib/grefcount.c`
- **Purpose:** Implements primitive reference counter operations for single-threaded (`grefcount`) and atomic (`gatomicrefcount`) cases.
- **Important symbols/config:** `g_ref_count_init/inc/dec/compare`, `g_atomic_ref_count_init/inc/dec/compare`; non-atomic uses negative range (starts at `-1`), atomic uses positive range (starts at `1`).
- **Dependencies:** `gatomic.h` for atomic math, `gmessages.h` for argument/saturation diagnostics.
- **Integration role:** Foundation utility used by higher-level GLib refcounted types (including rc-box).
- **Risks:** Non-atomic API requires strict single-thread ownership; saturation only logs critical and preserves process state.
- **Study notes:** `*_dec()` returning `TRUE` means object reached terminal state and counter storage is considered undefined until reinit.

### `sources/desktop/glib/glib/grefcount.h`
- **Purpose:** Declares refcount APIs, init constants, and optional fast macro inlines for GCC builds with disabled checks.
- **Important symbols/config:** `G_REF_COUNT_INIT` (`-1`), `G_ATOMIC_REF_COUNT_INIT` (`1`), API declarations (since 2.58), init macros (since 2.78), `G_DISABLE_CHECKS` macro implementations.
- **Dependencies:** `gatomic.h`, `gtypes.h`, GLib ABI/versioning macros.
- **Integration role:** Public low-level building block for custom GLib-style object lifetimes.
- **Risks:** `G_DISABLE_CHECKS` path removes runtime validation and can hide misuse; GCC statement-expression macros are compiler-specific behavior.
- **Study notes:** Macros include static-size/type assertions to catch some misuse at compile time.

### `sources/desktop/glib/glib/grefstring.c`
- **Purpose:** Implements refcounted strings, including optional global interning with deduplication.
- **Important symbols/config:** `GRefStringImpl` (len/ref_count/interned/flexible array), `g_ref_string_new/new_len/new_intern/acquire/release/length/equal`, global `interned_ref_strings` guarded by `G_LOCK`.
- **Dependencies:** `ghash.h` (intern table), `gthread.h` (locking), `gmessages.h`/`gtestutils.h`, atomic int ops.
- **Integration role:** Lightweight immutable string sharing primitive; API-compatible with `char*` while carrying hidden header metadata.
- **Risks:** Using API on plain `char*` is invalid; intern table can become hotspot under contention; leaks occur if interned refs are not released.
- **Study notes:** Release path has careful CAS + lock sequence to avoid race between last unref and interned lookup; string payload alignment is enforced for potential SIMD-friendly access.

### `sources/desktop/glib/glib/grefstring.h`
- **Purpose:** Public declarations for refcounted string operations and `GRefString` typedef.
- **Important symbols/config:** constructors/intern/acquire/release/length APIs (2.58), `g_ref_string_equal` (2.84), `typedef char GRefString`.
- **Dependencies:** `gmem.h`, `gmacros.h`.
- **Integration role:** Public ergonomic wrapper enabling refcounted-string usage in normal C string code.
- **Risks:** Typedef-to-`char` gives minimal static type distinction; cleanup must use refcount-aware destruction (`g_autoptr`) not raw free.
- **Study notes:** API contract relies on allocation provenance rather than type system enforcement.

### `sources/desktop/glib/glib/gregex.c`
- **Purpose:** Full GLib regex engine wrapper over PCRE2: compile, match (NFA + DFA), split, replace/interpolation, escaping, and `GMatchInfo` lifecycle.
- **Important symbols/config:** flag masks (`G_REGEX_*_MASK`), `GRegex`/`GMatchInfo` internals, PCRE2 flag mapping helpers, compile-error translation, JIT state machine (`JITStatus`, `enable_jit_with_match_options()`), replacement parser (`split_replacement()`/`expand_escape()`).
- **Dependencies:** PCRE2 (`pcre2.h`, 8-bit mode), GLib core types/strings/errors/lists/atomics/thread utils, gettext (`glibintl.h`).
- **Integration role:** Central text-processing subsystem for GLib consumers requiring Perl-like regex semantics with GLib error/reporting conventions.
- **Risks:** `GMatchInfo` retains pointer to caller string (lifetime-sensitive); raw-vs-UTF8 mode changes stepping semantics; complex option interactions (newline/BSR/JIT) can alter behavior; DFA path recompiles pattern with `PCRE2_NO_AUTO_POSSESS` for correctness.
- **Study notes:** Offsets are byte-based; empty-match loop prevention and duplicate-empty-match suppression are explicit; error mapping normalizes many PCRE2 codes into `GRegexError` domain.

### `sources/desktop/glib/glib/gregex.h`
- **Purpose:** Public regex API contract: errors, compile/match flags, opaque types, callbacks, and all regex/match/split/replace entry points.
- **Important symbols/config:** `GRegexError` enum/domain, `GRegexCompileFlags`, `GRegexMatchFlags`, `GRegexEvalCallback`, `GRegex`/`GMatchInfo` opaque structs, full function declarations with availability/deprecation tags.
- **Dependencies:** `gerror.h`, `gstring.h`, GLib macro/version machinery.
- **Integration role:** Stable ABI/API boundary for C users and bindings; defines semantic guarantees consumed by `gregex.c`.
- **Risks:** Bitmask evolution requires sync with internal masks in `gregex.c`; deprecated flags remain part of ABI and need compatibility handling.
- **Study notes:** Header documentation encodes many behavioral corner cases (partial matching, newline policy overrides, replacement semantics) that are implemented directly in `gregex.c`.

