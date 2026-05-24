# Research: sources/base-system/systemd/coccinelle/sd_event_source_disable_unref.cocci

Source group: `group-008414-f61f95d0229c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/coccinelle/.gitignore`
- Purpose: Ignore local Coccinelle cache output.
- Key symbols/config: `/.coccinelle-cache`.
- Dependencies/integration: Used by `run-coccinelle.sh` cache setup.
- Risks/study notes: None functionally; keeps repo clean from generated AST cache.

## FILE: `sources/base-system/systemd/coccinelle/bool-cast.cocci`
- Purpose: Simplify redundant boolean double-negation assignments.
- Key symbols/config: `b = !!(y)` / `b = !!y` -> `b = y`.
- Dependencies/integration: Relies on C type `bool` for safe coercion semantics.
- Risks/study notes: Verify `y` side effects are unchanged (they are evaluated once both before/after).

## FILE: `sources/base-system/systemd/coccinelle/bus-message-send.cocci`
- Purpose: Replace generic bus send call with specialized helper.
- Key symbols/config: `sd_bus_send(NULL, m, NULL)` -> `sd_bus_message_send(m)`.
- Dependencies/integration: Depends on equivalent semantics of wrapper API.
- Risks/study notes: Ensure no caller relied on explicit bus/reply-cookie arguments.

## FILE: `sources/base-system/systemd/coccinelle/check-pointer-deref.cocci`
- Purpose: Flag pointer parameters dereferenced without prior NULL contract.
- Key symbols/config: Context-mode match on `*param`; excludes asserts, `assert_return`, `ASSERT_PTR`, `POINTER_MAY_BE_NULL`, `_is_set()` checks.
- Dependencies/integration: Static analysis rule (no auto-fix) for systemd’s assert-first style.
- Risks/study notes: False positives/negatives possible; each hit needs human review (add assert vs runtime guard).

## FILE: `sources/base-system/systemd/coccinelle/close-above-stdio.cocci`
- Purpose: Normalize `fd > 2`/`fd >= 3` close patterns.
- Key symbols/config: Converts guarded `safe_close()` to `safe_close_above_stdio()`.
- Dependencies/integration: Uses helper encapsulating “do not close stdio” logic.
- Risks/study notes: Confirm helper behavior matches guard in all branches (including assignment form).

## FILE: `sources/base-system/systemd/coccinelle/cmp.cocci`
- Purpose: Replace manual tri-state compare ladders.
- Key symbols/config: if/else `return -1/1/0` -> `return CMP(x, y)`.
- Dependencies/integration: Requires `CMP` macro availability.
- Risks/study notes: Validate ordering semantics for signed/unsigned/macro operands.

## FILE: `sources/base-system/systemd/coccinelle/cond-omit-middle.cocci`
- Purpose: Use GCC shorthand ternary.
- Key symbols/config: `e ? e : x` -> `e ?: x`.
- Dependencies/integration: GCC extension reliance.
- Risks/study notes: Non-portable to strict non-GNU compilers.

## FILE: `sources/base-system/systemd/coccinelle/const-strlen.disabled`
- Purpose: Convert constant string length idioms to `STRLEN`.
- Key symbols/config: `sizeof(s)-1` / `strlen(s)` -> `STRLEN(s)`.
- Dependencies/integration: Disabled file (`.disabled`), likely opt-in.
- Risks/study notes: Disabled status suggests prior false positives or style contention.

## FILE: `sources/base-system/systemd/coccinelle/debug-logging.cocci`
- Purpose: Replace runtime debug-level checks with canonical macro.
- Key symbols/config: `log_get_max_level() >= LOG_DEBUG` variants -> `DEBUG_LOGGING`.
- Dependencies/integration: Requires `DEBUG_LOGGING` macro semantics.
- Risks/study notes: Check if call sites depended on explicit `_unlikely_()` annotation.

## FILE: `sources/base-system/systemd/coccinelle/div-round-up.cocci`
- Purpose: Canonicalize integer ceil-division expressions.
- Key symbols/config: `(x + y - 1) / y` variants -> `DIV_ROUND_UP(x, y)`.
- Dependencies/integration: Uses helper macro for readability/consistency.
- Risks/study notes: Guard for overflow/zero-divisor assumptions remains caller responsibility.

## FILE: `sources/base-system/systemd/coccinelle/dup-fcntl.cocci`
- Purpose: Prefer explicit descriptor floor in dup operations.
- Key symbols/config: `dup(fd)` -> `fcntl(fd, F_DUPFD, 3)`; excludes `src/test/test-fd-util.c`.
- Dependencies/integration: Depends on `fcntl` behavior and includes.
- Risks/study notes: Semantic difference matters (minimum fd); intentional but verify call-site assumptions.

## FILE: `sources/base-system/systemd/coccinelle/empty-or-dash.cocci`
- Purpose: Collapse common string-empty-or-`"-"` predicate.
- Key symbols/config: `(isempty(s) || streq(s, "-"))` -> `empty_or_dash(s)`.
- Dependencies/integration: Uses shared string utility helper.
- Risks/study notes: Improves consistency; semantics should match exactly.

## FILE: `sources/base-system/systemd/coccinelle/empty-or-root.cocci`
- Purpose: Normalize empty-or-root path checks.
- Key symbols/config: Converts checks to `empty_or_root(s)` and negation.
- Dependencies/integration: Depends on `path_equal` equivalent inside helper.
- Risks/study notes: Ensure helper treats `NULL`/empty identically to original pattern.

## FILE: `sources/base-system/systemd/coccinelle/empty-to-null.cocci`
- Purpose: Replace ternary nullification with helper.
- Key symbols/config: `isempty(s) ? NULL : s` -> `empty_to_null(s)`; excludes macro definition area via Python position guard.
- Dependencies/integration: Uses `script:python()` location filtering.
- Risks/study notes: Location hack is brittle; tied to Coccinelle internal `current_element` behavior.

## FILE: `sources/base-system/systemd/coccinelle/empty-to-root.cocci`
- Purpose: Replace root-defaulting patterns with helper.
- Key symbols/config: `empty_or_root ? "/" : s` and `s ? s : "/"` forms -> `empty_to_root(s)`.
- Dependencies/integration: Centralizes path normalization idiom.
- Risks/study notes: `s ? s : "/"` replacement assumes empty string should map to `/` too; verify intended semantics.

## FILE: `sources/base-system/systemd/coccinelle/enotsup.cocci`
- Purpose: Normalize unsupported-op errno macro.
- Key symbols/config: `ENOTSUP` -> `EOPNOTSUPP`.
- Dependencies/integration: Aligns portable errno usage.
- Risks/study notes: Usually aliases, but standard guidance prefers `EOPNOTSUPP`.

## FILE: `sources/base-system/systemd/coccinelle/equals-null.cocci`
- Purpose: Idiomatic NULL comparisons.
- Key symbols/config: `e == NULL` -> `!e`, `e != NULL` -> `e` in if-conditions.
- Dependencies/integration: Style-level cleanup only.
- Risks/study notes: Safe for pointers; ensure no overloaded macro weirdness.

## FILE: `sources/base-system/systemd/coccinelle/errno-check.cocci`
- Purpose: Fix incorrect sign in `errno` comparisons.
- Key symbols/config: `errno == -c`/`!= -c` -> compare with positive `c`.
- Dependencies/integration: `errno` stores positive code.
- Risks/study notes: High-value correctness rule; catches common bug.

## FILE: `sources/base-system/systemd/coccinelle/errno-wrapper.cocci`
- Purpose: Replace repeated `(r < 0 && ERRNO_IS_...)` idiom.
- Key symbols/config: Converts to `ERRNO_IS_NEG_*` helpers.
- Dependencies/integration: Uses specialized negative-error wrappers.
- Risks/study notes: Ensure wrapper macros exactly mirror short-circuit logic.

## FILE: `sources/base-system/systemd/coccinelle/errno.cocci`
- Purpose: Simplify/normalize error logging return-value flows.
- Key symbols/config: Regex-matched `log_*_errno` and unit/link/netdev/device/token variants; rewrites `r=-e`, `return r`, split assign+return into direct returns/assignments.
- Dependencies/integration: Heavy reliance on function naming conventions and negative errno style.
- Risks/study notes: Complex multi-rule interactions; review transformed control flow for side-effect order.

## FILE: `sources/base-system/systemd/coccinelle/exit-0.cocci`
- Purpose: Replace magic numeric exits with standard macros.
- Key symbols/config: `exit/_exit(0|1)` -> `EXIT_SUCCESS/EXIT_FAILURE`.
- Dependencies/integration: Requires `<stdlib.h>` semantics already present.
- Risks/study notes: Pure readability/portability improvement.

## FILE: `sources/base-system/systemd/coccinelle/flags-set.cocci`
- Purpose: Replace bitmask equality checks with helper macro.
- Key symbols/config: `((x & y) == y)` variants -> `FLAGS_SET(x, y)`; Python-based file/function exclusions.
- Dependencies/integration: Depends on helper readability and exact bit semantics.
- Risks/study notes: Exclusion list indicates known confusing/bad rewrite contexts.

## FILE: `sources/base-system/systemd/coccinelle/fopen-unlocked.cocci`
- Purpose: Migrate stdio open/setup sequences to unlocked helper APIs.
- Key symbols/config: `fopen`+`__fsetlocking`/`fdopen` patterns -> `fopen_unlocked`, `fdopen_unlocked`, `open_memstream_unlocked`; preserves ENOENT remaps.
- Dependencies/integration: Ties to systemd wrappers returning negative errno.
- Risks/study notes: Must verify variable `r` exists and branch logic remains equivalent.

## FILE: `sources/base-system/systemd/coccinelle/free_and_replace.cocci`
- Purpose: Collapse move-and-null ownership transfer patterns.
- Key symbols/config: `free(p); p=q; q=NULL;` -> `free_and_replace(p, q)` (with/without `return 0` form).
- Dependencies/integration: Depends on helper that frees old and nulls source.
- Risks/study notes: Ensure `q` is safe to null in caller context.

## FILE: `sources/base-system/systemd/coccinelle/hashmap_free.cocci`
- Purpose: Normalize `set_free`/`hashmap_free` usage with assignment-to-NULL idiom.
- Key symbols/config: `p = set_free(p)` / `p = hashmap_free(p)` and removal of redundant `if (p)`.
- Dependencies/integration: Assumes free helpers accept NULL and return NULL.
- Risks/study notes: Safe simplification if helper contracts hold.

## FILE: `sources/base-system/systemd/coccinelle/htonl.cocci`
- Purpose: Prefer explicit endian-conversion APIs.
- Key symbols/config: `htonl/htons/ntohl/ntohs` -> `htobe32/htobe16/be32toh/be16toh`.
- Dependencies/integration: Requires endian utility availability.
- Risks/study notes: Improves clarity across host/network contexts.

## FILE: `sources/base-system/systemd/coccinelle/in_set.cocci`
- Purpose: Replace OR chains of equality checks with `IN_SET`.
- Key symbols/config: Supports 2..6 constants; excludes `assert_cc` context and `JsonVariant*`.
- Dependencies/integration: Uses type restrictions and performance cap.
- Risks/study notes: Macro argument type limits are explicit; exclusion avoids unsupported cases.

## FILE: `sources/base-system/systemd/coccinelle/iovec-make.cocci`
- Purpose: Canonicalize iovec initialization/update patterns.
- Key symbols/config: field assignments -> `IOVEC_MAKE`, `IOVEC_MAKE_STRING`; excludes certain functions via Python guard.
- Dependencies/integration: Relies on iovec helper macros.
- Risks/study notes: Pointer-form rewrite (`*x = IOVEC_MAKE`) intentionally skipped in “funky” contexts.

## FILE: `sources/base-system/systemd/coccinelle/isempty.cocci`
- Purpose: Replace size/length comparisons with `*_isempty` helpers.
- Key symbols/config: Covers `strv`, `strlen`, `hashmap`, `set`, `fdset`, `prioq`, `table`; several file exclusions.
- Dependencies/integration: Depends on helper APIs and nonnegative size semantics.
- Risks/study notes: Exclusions mark places where direct size checks are required for tests/headers.

## FILE: `sources/base-system/systemd/coccinelle/log-json.cocci`
- Purpose: Combine logging and error return into one call.
- Key symbols/config: `json_log(...,0,...) ; return -e;` -> `return json_log(..., SYNTHETIC_ERRNO(e), ...)`.
- Dependencies/integration: Uses synthetic errno wrapper convention.
- Risks/study notes: Verify caller expects logging function return value directly.

## FILE: `sources/base-system/systemd/coccinelle/malloc_multiply.cocci`
- Purpose: Replace multiplication-in-malloc with overflow-aware helper.
- Key symbols/config: `malloc(n*m)` variants -> `malloc_multiply(n, m)`.
- Dependencies/integration: Depends on helper overflow handling.
- Risks/study notes: Strong safety improvement for allocation arithmetic.

## FILE: `sources/base-system/systemd/coccinelle/memcmp.cocci`
- Purpose: Replace `iovec_memcmp(...) ==/!= 0` with equality helper.
- Key symbols/config: Converts assertions too (`ASSERT_EQ` -> `ASSERT_TRUE` etc.); excludes iovec util header/test.
- Dependencies/integration: Requires `iovec_equal`.
- Risks/study notes: Exclusions avoid self-referential churn in implementation/tests.

## FILE: `sources/base-system/systemd/coccinelle/mempcpy.cocci`
- Purpose: Fold copy+pointer-advance idiom into one call.
- Key symbols/config: `memcpy(...); x += z;` -> `x = mempcpy(...)` (and `_safe` variant).
- Dependencies/integration: Uses return-pointer semantics.
- Risks/study notes: Ensure `x` type matches pointer arithmetic expectations.

## FILE: `sources/base-system/systemd/coccinelle/memzero.cocci`
- Purpose: Standardize zeroing idioms.
- Key symbols/config: `memset/bzero` struct/pointer forms -> `zero(...)`; generic zeroing -> `memzero(...)`.
- Dependencies/integration: Helper macros must preserve type-safe sizing.
- Risks/study notes: Good for readability; verify no intentional nonzero fill semantics were matched accidentally.

## FILE: `sources/base-system/systemd/coccinelle/mfree.cocci`
- Purpose: Normalize deallocation idioms around `mfree`/`free`.
- Key symbols/config: `free(x); return NULL;` -> `return mfree(x)`; `p= NULL` patterns -> `p = mfree(p)`; removes redundant `if (p)` and converts standalone `mfree(p)` to `free(p)`.
- Dependencies/integration: Encodes systemd convention: use `mfree` when consuming return value, `free` for standalone release.
- Risks/study notes: This file is intentionally asymmetric; review transformed call sites for style-policy fit.

## FILE: `sources/base-system/systemd/coccinelle/no-if-assignments.cocci`
- Purpose: Eliminate assignment inside condition.
- Key symbols/config: `if ((r=q) <p)` style -> split assignment then conditional.
- Dependencies/integration: Readability/static-analysis friendliness.
- Risks/study notes: Slight scope/sequence changes; check macro-heavy contexts.

## FILE: `sources/base-system/systemd/coccinelle/not_in_set.cocci`
- Purpose: Replace AND chains of inequality checks.
- Key symbols/config: `e != n0 && ...` -> `!IN_SET(e, ...)` for 2..6 constants; excludes `JsonVariant*`.
- Dependencies/integration: Mirrors `in_set.cocci` style and limits.
- Risks/study notes: Ensure no short-circuit side-effect expressions are involved (constants are expected).

## FILE: `sources/base-system/systemd/coccinelle/o-ndelay.cocci`
- Purpose: Replace legacy nonblocking flag macro.
- Key symbols/config: `O_NDELAY` -> `O_NONBLOCK`.
- Dependencies/integration: Standard POSIX-style normalization.
- Risks/study notes: Usually equivalent; improves portability/readability.

## FILE: `sources/base-system/systemd/coccinelle/parsing_hacks.h`
- Purpose: Provide macro stubs/hints so Coccinelle can parse systemd code correctly.
- Key symbols/config: Simplified `TEST`/`TEST_RET`, dropped attributes (`_cleanup_`), iterator tags (`YACFE_ITERATOR`), `SIZEOF` workaround, zlib macro workarounds.
- Dependencies/integration: Consumed via `spatch --macro-file-builtins` in runner script.
- Risks/study notes: Critical infra file; stale hacks can create false matches or parse failures if code patterns evolve.

## FILE: `sources/base-system/systemd/coccinelle/reallocarray.cocci`
- Purpose: Replace multiply-in-realloc with safer API.
- Key symbols/config: `realloc(p, n*m)` variants -> `reallocarray(p, n, m)`.
- Dependencies/integration: Needs libc/helper support for `reallocarray`.
- Risks/study notes: Safety/readability boost; ensure portability in target build env.

## FILE: `sources/base-system/systemd/coccinelle/redundant-if.cocci`
- Purpose: Collapse equivalent adjacent returns on same variable.
- Key symbols/config: patterns like `<0` then `==0` returns -> `<=0`; plus nonzero simplification.
- Dependencies/integration: Control-flow simplification.
- Risks/study notes: Only safe when both branches return same `r`; rule encodes that.

## FILE: `sources/base-system/systemd/coccinelle/run-coccinelle.sh`
- Purpose: Driver to run one/all Coccinelle rules across tracked C files.
- Key symbols/config: excluded path globs; `-i` in-place mode; tool checks (`spatch`, GNU `parallel`); cache dir; `--max-args=10`; include paths; `--macro-file-builtins parsing_hacks.h`; undefines `SD_BOOT` and `ENABLE_DEBUG_HASHMAP`.
- Dependencies/integration: Integrates with git file list and per-rule execution; central automation entrypoint.
- Risks/study notes: File filtering via shell substitution is brittle; large memory footprint mitigated via batching/caching.

## FILE: `sources/base-system/systemd/coccinelle/safe_close-no-if.cocci`
- Purpose: Remove redundant guard before `safe_close`.
- Key symbols/config: guarded block -> `fd = safe_close(fd);`.
- Dependencies/integration: Assumes `safe_close` handles invalid fds.
- Risks/study notes: Valid only if helper is idempotent for negative descriptors.

## FILE: `sources/base-system/systemd/coccinelle/safe_close.cocci`
- Purpose: Canonicalize close-and-invalidate sequences.
- Key symbols/config: `close/close_nointr/safe_close` + `fd=-EBADF` -> `fd = safe_close(fd)`.
- Dependencies/integration: Depends on `safe_close` returning `-EBADF`.
- Risks/study notes: Behavior around close errors is encapsulated; verify caller didn’t need raw `close` result.

## FILE: `sources/base-system/systemd/coccinelle/safe_closedir.cocci`
- Purpose: Normalize directory stream cleanup.
- Key symbols/config: `closedir` + NULL/reset/guard forms -> `safe_closedir` (assigned or standalone).
- Dependencies/integration: helper must accept NULL and return NULL.
- Risks/study notes: Straightforward resource-management cleanup.

## FILE: `sources/base-system/systemd/coccinelle/safe_fclose.cocci`
- Purpose: Normalize FILE* cleanup patterns.
- Key symbols/config: `fclose` + NULL/reset/guard forms -> `safe_fclose`.
- Dependencies/integration: Same helper-contract assumptions as `safe_closedir`.
- Risks/study notes: Ensure return value from `fclose` was not semantically needed in dropped forms.

## FILE: `sources/base-system/systemd/coccinelle/sd_build_pair.cocci`
- Purpose: Replace nested JSON build macros with typed pair helpers.
- Key symbols/config: `SD_JSON_BUILD_PAIR(key, SD_JSON_BUILD_*)` -> `SD_JSON_BUILD_PAIR_*`; excludes `src/test/test-json.c`.
- Dependencies/integration: Depends on specialized pair macros.
- Risks/study notes: Exclusion indicates tests may intentionally exercise old forms.

## FILE: `sources/base-system/systemd/coccinelle/sd_event_source_disable_unref.cocci`
- Purpose: Collapse disable+unref event source sequences.
- Key symbols/config: patterns with `sd_event_source_set_enabled(..., SD_EVENT_OFF)` then unref -> `sd_event_source_disable_unref`.
- Dependencies/integration: helper encapsulates optional cast-to-void and pointer-return variants.
- Risks/study notes: Ensure helper side effects/order exactly match two-call sequence.

## FILE: `sources/base-system/systemd/coccinelle/set_ensure_put.cocci`
- Purpose: Replace ensure-allocated + put two-step with one helper.
- Key symbols/config: `set_ensure_allocated` + error check + `set_put` -> `set_ensure_put`.
- Dependencies/integration: uses helper preserving allocation+insert semantics.
- Risks/study notes: Check return-code compatibility where callers distinguish “already present”.

## FILE: `sources/base-system/systemd/coccinelle/siphash24.cocci`
- Purpose: Switch to type-safe hash helpers.
- Key symbols/config: `siphash24_compress(&p, sizeof(p), s)` -> `siphash24_compress_typesafe`; in_addr case -> `in_addr_hash_func`.
- Dependencies/integration: depends on dedicated hash wrappers for typed data.
- Risks/study notes: Reduces size/typedness bugs in hashing calls.

## FILE: `sources/base-system/systemd/coccinelle/strdupa.cocci`
- Purpose: Replace raw stack-dup string macros with safer variants.
- Key symbols/config: `strdupa/strndupa` -> `strdupa_safe/strndupa_safe`.
- Dependencies/integration: helper macros likely add NULL/overflow guards.
- Risks/study notes: Confirm macro availability in all translation units.

## FILE: `sources/base-system/systemd/coccinelle/strempty.cocci`
- Purpose: Normalize nullable-string fallback idioms.
- Key symbols/config: ternary/`if (!s)` forms -> `strempty`, `strnull`, `strna`; complex Python guards to avoid transforming macro-definition/top-level edge cases.
- Dependencies/integration: heavily relies on Coccinelle position metadata quirks.
- Risks/study notes: Guard comments document fragile workaround (`something_else` sentinel).

## FILE: `sources/base-system/systemd/coccinelle/strjoin.cocci`
- Purpose: Remove unnecessary trailing `NULL` sentinel in `strjoin` calls.
- Key symbols/config: `strjoin(args, NULL)` forms -> `strjoin(args)`; excludes `test_strjoin`.
- Dependencies/integration: depends on variadic API accepting omitted sentinel in this wrapper.
- Risks/study notes: Ensure transformed calls still terminate argument list correctly at compile-time macro layer.

## FILE: `sources/base-system/systemd/coccinelle/strjoina.cocci`
- Purpose: Similar sentinel cleanup for `strjoina`.
- Key symbols/config: `strjoina(m, s, NULL)` -> `strjoina(m, s)`; excludes `test_strjoina`.
- Dependencies/integration: variadic macro/function wrapper behavior.
- Risks/study notes: Same caution as `strjoin.cocci`.

## FILE: `sources/base-system/systemd/coccinelle/strv_free.cocci`
- Purpose: Normalize string-vector free/reset patterns.
- Key symbols/config: `strv_free(p); p=NULL;` and guarded forms -> `p = strv_free(p)`; removes redundant guards.
- Dependencies/integration: helper returns NULL and tolerates NULL input.
- Risks/study notes: Safe style unification.

## FILE: `sources/base-system/systemd/coccinelle/swap-two.cocci`
- Purpose: Replace manual temp-variable swap.
- Key symbols/config: `z=x; x=y; y=z;` -> `SWAP_TWO(x, y)`.
- Dependencies/integration: Requires swap macro definition and compatible types.
- Risks/study notes: Ensure temp variable `z` wasn’t used elsewhere in matched block (rule expects exact sequence).

## FILE: `sources/base-system/systemd/coccinelle/synthetic-errno.cocci`
- Purpose: Normalize log+`return -e` patterns to `*_errno(SYNTHETIC_ERRNO(e), ...)` forms across many log families.
- Key symbols/config: Covers global and unit/link/netdev/device/token log APIs; wraps literal errno constants too; includes explicit ignore cases.
- Dependencies/integration: central to systemd’s synthetic errno and logging conventions.
- Risks/study notes: Very broad rule set; exception blocks indicate behavior-sensitive call sites that must stay manual.

## FILE: `sources/base-system/systemd/coccinelle/take-fd.cocci`
- Purpose: Replace fd move-and-invalidate sequences with `TAKE_FD`.
- Key symbols/config: `p=q; q=-EBADF;` (+return form) -> `TAKE_FD(q)`; excludes `errno` target explicitly.
- Dependencies/integration: ownership-transfer helper for file descriptors.
- Risks/study notes: Comment notes SmPL limits around matching lvalues like `x->fd`; coverage may be partial.

## FILE: `sources/base-system/systemd/coccinelle/take-ptr.cocci`
- Purpose: Replace pointer move-and-null with `TAKE_PTR`.
- Key symbols/config: `p=q; q=NULL;` (+return form) -> `TAKE_PTR(q)`.
- Dependencies/integration: ownership-transfer utility macro.
- Risks/study notes: Verify that nulling source is always intended ownership semantics.

## FILE: `sources/base-system/systemd/coccinelle/timestamp-is-set.cocci`
- Purpose: Canonicalize timestamp validity checks.
- Key symbols/config: many boolean permutations involving `0` and `USEC_INFINITY` -> `timestamp_is_set(x)` / negation; excludes implementation file.
- Dependencies/integration: codifies shared temporal predicate.
- Risks/study notes: Good for consistency; rule breadth reduces logical drift but must avoid non-usec domains.

## FILE: `sources/base-system/systemd/coccinelle/while-true.cocci`
- Purpose: Standardize infinite-loop spelling.
- Key symbols/config: `while (true)` / `while (1)` -> `for (;;)` preserving body statement.
- Dependencies/integration: style-only transformation.
- Risks/study notes: No semantic change expected.

## FILE: `sources/base-system/systemd/coccinelle/xsprintf.cocci`
- Purpose: Replace bounded `snprintf` into fixed buffer with helper.
- Key symbols/config: `snprintf(e, sizeof(e), fmt, ...)` -> `xsprintf(e, fmt, ...)`.
- Dependencies/integration: relies on `xsprintf` convention/macros in codebase.
- Risks/study notes: Ensure destination is true array where `sizeof(e)` meant buffer size.

## FILE: `sources/base-system/systemd/coccinelle/zz-drop-braces.cocci`
- Purpose: Late-pass formatting cleanup: remove single-statement braces in `if`.
- Key symbols/config: transforms `if (e) { e1; }` / `return e1;` forms; excludes `lookup3.c`.
- Dependencies/integration: Filename prefix `zz-` suggests ordering after semantic transforms.
- Risks/study notes: Pure style; run last to avoid interfering with pattern matching of other rules.

