# Research: sources/base-system/gawk/support/regex_internal.h

Source group: `group-002173-725afba79ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/support/regex.h`
- **Purpose:** Public API/ABI contract for GNU/POSIX regex: syntax flags, compile/exec flags, error codes, core structs (`regex_t`, `regmatch_t`), and exported functions (`regcomp`, `regexec`, GNU `re_*` APIs).
- **Important symbols/configuration:** `reg_syntax_t` bitmask family (`RE_*`), syntax presets (`RE_SYNTAX_*`), `RE_DUP_MAX`, `REG_*` cflags/eflags, `reg_errcode_t`, `struct re_pattern_buffer` bitfields (`no_sub`, `not_bol`, `newline_anchor`), `_REGEX_LARGE_OFFSETS` width switch.
- **Dependencies:** `<sys/types.h>` and compiler feature macros (`_GNU_SOURCE`, `_XOPEN_SOURCE`, `_LIBC`, restrict/access attributes).
- **Integration role:** Boundary layer used by parser/compiler (`regcomp.c`) and executor (`regexec.c`), plus GNU compatibility entry points (`re_search`, `re_match`, etc.).
- **Risks:** ABI-sensitive layout/bitfields; subtle behavior coupling between syntax bits; legacy `int`-width limits when `_REGEX_LARGE_OFFSETS` is off; `translate` ownership requirements around `regfree`.
- **Study notes:** Track how `re_syntax_options` and per-pattern `syntax` diverge; map each `REG_*` flag to runtime checks in `regexec.c`; follow how `re_nsub`/`no_sub` alter capture handling.

## `sources/base-system/gawk/support/regex_internal.c`
- **Purpose:** Internal engine utilities: string buffer construction/reconstruction (byte/wide/casefold/translation), node-set operations, DFA node/state creation and hashing.
- **Important symbols/configuration:** `re_string_allocate/construct/reconstruct`, `build_wcs_*`, `re_string_context_at`; set ops (`re_node_set_*`); DFA builders (`re_dfa_add_node`, `re_acquire_state*`, `create_ci_newstate`, `create_cd_newstate`).
- **Dependencies:** `regex_internal.h` types/macros (`re_string_t`, `re_dfa_t`, `re_dfastate_t`, `re_node_set`, `IS_EPSILON_NODE`, `NOT_SATISFY_PREV_CONSTRAINT`), libc multibyte APIs (`__mbrtowc`, `__wcrtomb`, `__towupper`), allocation wrappers.
- **Integration role:** Feeds `regexec.c` and compile phases with normalized input, context classification, and canonicalized DFA states.
- **Risks:** Complex multibyte/casefold offset mapping (`offsets_needed`) can desync raw vs transformed indices; many realloc/error paths; performance hotspots in repeated set merges/inserts.
- **Study notes:** First trace `re_string_reconstruct` control flow; then verify invariants of `valid_len`, `valid_raw_len`, `raw_mbs_idx`; separately trace context-dependent state construction.

## `sources/base-system/gawk/support/regex_internal.h`
- **Purpose:** Core internal type system and portability layer for the regex engine.
- **Important symbols/configuration:** fundamental types (`Idx`, `re_hashval_t`), token/node/state structs (`re_token_t`, `re_dfastate_t`, `re_dfa_t`), match context structs, bitset ops, context/constraint macros, lock abstraction macros.
- **Dependencies:** libc/gnulib portability headers (`intprops.h`, `verify.h`, locale/wchar headers, optional lock backends), `_LIBC`/`GNULIB_*`/`GAWK` compile-time switches.
- **Integration role:** Shared contract for compile and execute units (`regcomp`, `regexec`, `regex_internal.c`), especially state/log/backref data plumbing.
- **Risks:** Heavy macro indirection can hide semantic differences by platform; struct bitfields and compile-time feature branches are fragile; thread-safety depends on lock branch selected at build time.
- **Study notes:** Build a quick map of `_LIBC` vs non-`_LIBC` macro substitutions (`__mbrtowc`, locks, gettext) before debugging behavior differences.

## `sources/base-system/gawk/support/regexec.c`
- **Purpose:** Main matching runtime: POSIX `regexec`, GNU search/match frontends, DFA traversal, backreference handling, capture register assignment, and pruning/sifting for valid paths.
- **Important symbols/configuration:** entry points (`regexec`, `re_search*`, `re_match*`), core pipeline (`re_search_internal`), matcher (`check_matching`, `transit_state*`), pruning (`prune_impossible_nodes`, `sift_states_backward`), capture resolution (`set_regs`, fail stack), transition table builder (`build_trtable`).
- **Dependencies:** `regex_internal.h` internals, precompiled `regex_t`/`re_dfa_t`, string reconstruction helpers, node-set/state acquisition helpers, locale-sensitive byte acceptance.
- **Integration role:** Consumes DFA and syntax decisions produced at compile time; returns POSIX/GNU result formats while preserving historical semantics.
- **Risks:** High algorithmic complexity around backrefs and epsilon paths; many `REG_ESPACE` failure edges; recovery logic for multibyte transitions is subtle; correctness depends on synchronized state log and buffer growth.
- **Study notes:** Read in layers: (1) API stubs, (2) `re_search_internal` loop and fastmap path selection, (3) backref/capture path (`set_regs`, `get_subexp`), (4) transition table grouping.

## `sources/base-system/gawk/support/verify.h`
- **Purpose:** Portable compile-time assertion and assumption utilities across C/C++ standards and compiler quirks.
- **Important symbols/configuration:** `_GL_VERIFY`, `_GL_VERIFY_TRUE`, `verify`, `verify_expr`, `assume`, fallback `static_assert`/_`Static_assert` shims, `_GL_COUNTER` gensym machinery.
- **Dependencies:** compiler feature macros (`__STDC_VERSION__`, `__cplusplus`, GCC/Clang/MSVC checks), optional builtins (`__builtin_unreachable`, `__builtin_trap`).
- **Integration role:** Infrastructure header used by internal code (e.g., `DEBUG_ASSERT` fallback path via `assume`) to enforce invariants with minimal runtime cost.
- **Risks:** Macro-heavy; edge-case compiler/preprocessor incompatibilities; misuse of `assume` can hide real bugs by permitting undefined behavior.
- **Study notes:** Distinguish declaration-context `verify` from expression-context `verify_expr`; audit any assumptions that rely on non-constant predicates.

## `sources/base-system/gawk/support/xalloc.h`
- **Purpose:** Checked allocation helpers (gnulib-style), with GAWK-local inline implementations included here for regex/dfa support.
- **Important symbols/configuration:** `xmalloc/xcalloc/xrealloc/xzalloc/xnmalloc/xnrealloc/x2nrealloc/xpalloc/xmemdup/xstrdup`, `xalloc_die`, overflow guard `xalloc_oversized`, `GAWK` branch with local fatal path (`r_fatal`).
- **Dependencies:** `intprops.h` overflow macros, libc allocators, `errno`/`strerror` (GAWK path), `idx_t` sizing for growth helpers.
- **Integration role:** Memory-safety utility layer for regex/dfa code paths that must fail hard or return explicit allocation errors predictably.
- **Risks:** Header contains function definitions under `GAWK`, so ODR/multiple-definition risks if included inconsistently; behavior differs from pure declarations depending on `HAVE_INLINE`/`GAWK`; mixed policy (die-on-OOM vs error-return in regex internals) can complicate integration reasoning.
- **Study notes:** Confirm compilation units that include this header and whether `GAWK` is defined there; map which call sites expect fatal OOM vs recoverable `REG_ESPACE`.

