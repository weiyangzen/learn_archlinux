# Research: sources/virtualization-containers/qemu/scripts/coccinelle/memory-region-housekeeping.cocci

Source group: `group-036624-eda8bc032b53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cpu-reset.cocci`
- **Purpose:** Migrates target CPU reset plumbing from `CPUState`-typed parent reset callbacks to `DeviceState`/`DeviceReset` style APIs.
- **Key symbols/config:** Rewrites `void (*parent_reset)(CPUState *cpu)` to `DeviceReset parent_reset`; swaps `cpu_class_set_parent_reset(cc, ...)` to `device_class_set_parent_reset(dc, ...)`; changes reset function signature to `resetfn(DeviceState *dev)` and inserts `CPUState *cpu = CPU(dev)`.
- **Dependencies/integration:** Assumes QEMU reset APIs (`device_class_set_parent_reset`, `CPU(dev)`) and specific local names (`dc`, `cc`, `parent_reset`); intended for `target/` via `spatch ... --include-headers`.
- **Risks/study notes:** Heavily assumption-driven; unusual local naming or pre-existing `dev` variable can break or mis-transform; review each converted reset function for parent chaining correctness (`cc->parent_reset(dev)`).

## `cpu_restore_state.cocci`
- **Purpose:** Simplifies and modernizes callsites around `cpu_restore_state`.
- **Key symbols/config:** Removes `if (A) { cpu_restore_state(C, A); }` guard; folds `cpu_restore_state(C, A); cpu_loop_exit(C);` into `cpu_loop_exit_restore(C, A);`.
- **Dependencies/integration:** Depends on semantics that `cpu_restore_state` is safe when condition is false/null-equivalent and on availability of `cpu_loop_exit_restore`.
- **Risks/study notes:** Behavioral safety hinges on API guarantees; validate architecture-specific exception paths after rewrite.

## `device-reset.cocci`
- **Purpose:** Replaces direct `DeviceClass::reset` field assignment with helper API.
- **Key symbols/config:** Converts `dc->reset = resetfn;` and `dc->reset = &resetfn;` to `device_class_set_legacy_reset(dc, resetfn);`.
- **Dependencies/integration:** Requires `DeviceClass *dc` local and helper function in tree; run scoped to `hw/`.
- **Risks/study notes:** Script header comments mention CPU assumptions that are unrelated here, so maintainers should not trust comments blindly; verify callsites where function-pointer typing is subtle.

## `err-bad-newline.cocci`
- **Purpose:** Static checker to find error/report format strings containing newline characters.
- **Key symbols/config:** Matches many reporting APIs (`error_report`, `warn_report`, `error_setg*`, etc.), Python prints `file:line:col:fmt` if `"\\n"` appears.
- **Dependencies/integration:** Diagnostic-only; no auto-fix; relies on Coccinelle Python scripting.
- **Risks/study notes:** String-detection is textual and may flag escaped/newline-containing macro expansions; intended as triage list for manual cleanup.

## `error-use-after-free.cocci`
- **Purpose:** Prevents trivial use-after-free/reuse of `Error *` after reporting/freeing.
- **Key symbols/config:** After `error_free`, `error_report_err`, `warn_report_err`, etc., inserts `err = NULL;`; guarded by control-flow exclusions (`when != err = NULL`, `when != exit(...)`).
- **Dependencies/integration:** Uses `@exists` to apply on applicable flows; expects subsequent call `fn2(..., err, ...)` pattern.
- **Risks/study notes:** Only catches simple local patterns; may miss aliasing or interprocedural uses; inserted nulling may expose latent logic that assumed non-null stale pointer.

## `error_propagate_null.cocci`
- **Purpose:** Removes redundant null guards before `error_propagate`.
- **Key symbols/config:** Rewrites `if (L) { error_propagate(E, L); }` to unconditional `error_propagate(E, L);`.
- **Dependencies/integration:** Depends on API contract that `error_propagate(..., NULL)` is a no-op.
- **Risks/study notes:** Safe only if all builds use the same semantics; check local wrappers/macros don’t alter behavior.

## `errp-guard.cocci`
- **Purpose:** Large migration to normalize `Error **errp` usage and adopt `ERRP_GUARD()`.
- **Key symbols/config:** Renames unusual `_errp` parameter names to `errp`; injects `ERRP_GUARD();`; rewrites local-error propagation patterns; introduces helper calls like `error_free_errp(errp)`; includes warning-only rules (`check1`, `check2`) via Python.
- **Dependencies/integration:** Excludes `util/error.c`; relies on `include/qapi/error.h` semantics and on nonstandard temporary rename trick (`errp -> ____ -> errp`) to chain rules.
- **Risks/study notes:** High-complexity semantic patch with acknowledged limitations; can overmatch name-based patterns; warning output should gate manual review, especially functions with multiple local errors/propagations.

## `exec_rw_const.cocci`
- **Purpose:** Modernizes memory access helpers for const-correctness and clearer read/write intent.
- **Key symbols/config:** Converts numeric bool args (`0/1`) to `false/true`; rewrites `address_space_rw(..., const-cast, ..., 1)` to `address_space_write`; replaces constant-`is_write` `address_space_rw` with `address_space_read/write`; removes redundant casts across memory APIs.
- **Dependencies/integration:** Assumes C99 bool usage and availability of specialized helpers.
- **Risks/study notes:** Cast removal can expose previously hidden type mismatches; verify ambiguous macro-expanded arguments.

## `inplace-byteswaps.cocci`
- **Purpose:** Replaces in-place endian-swap helpers with assignment-based non-in-place variants to avoid UB on packed fields.
- **Key symbols/config:** Patterns like `be32_to_cpus(&E)` become `E = be32_to_cpu(E)` across 16/32/64 and LE/BE directions.
- **Dependencies/integration:** Depends on equivalent conversion macros/functions existing.
- **Risks/study notes:** Assignment form may evaluate `E` differently if `E` has side effects; intended for plain lvalues.

## `memory-region-housekeeping.cocci`
- **Purpose:** Cleans and modernizes `MemoryRegion` initialization patterns.
- **Key symbols/config:** Converts `init_ram + set_readonly(true)` to `memory_region_init_rom`; emits warnings for potential ROM conversions; removes redundant readonly on ROM alias; replaces `NULL` owner with `OBJECT(dev)`/`obj` in device init functions.
- **Dependencies/integration:** Uses device-function signatures with `DeviceState *dev`; relies on QOM ownership conventions.
- **Risks/study notes:** Owner conversion intentionally skips non-`NULL` owners; heuristic conversion might miss ordering-sensitive cases between init and readonly calls.

## `overflow_muldiv64.cocci`
- **Purpose:** Finds potentially overflowing `muldiv64` calls where multiplicands are 64-bit/long types.
- **Key symbols/config:** Matches `muldiv64(a,b,c)` with wide `a,b`; Python prints positional warning.
- **Dependencies/integration:** Audit-only checker; no rewrite.
- **Risks/study notes:** Flags “potential” overflow, so false positives expected; requires manual arithmetic-range reasoning.

## `qobject.cocci`
- **Purpose:** Replaces verbose QObject/QDict/QList constructions with convenience macros.
- **Key symbols/config:** `qobject_ref(QOBJECT(E)) -> qobject_ref(E)`, `qdict_put(..., qnum_from_int(E)) -> qdict_put_int(...)`, analogous bool/str/null and QList forms.
- **Dependencies/integration:** Requires newer macro/helper API in qobject containers.
- **Risks/study notes:** Mostly mechanical readability upgrade; verify ownership/refcount semantics remain identical for wrapped constructors.

## `qom-parent-type.cocci`
- **Purpose:** Highlights suspicious struct inheritance where non-`*Class` objects embed a `*Class` parent.
- **Key symbols/config:** Matches `struct obj_t { parent_t fld; ... }` with `parent_t` ending in `Class`; Python filter keeps only `obj_t` not ending in `Class`; replacement marks line with `*` (report-style annotation).
- **Dependencies/integration:** Designed as diagnostic marker, not standard code rewrite.
- **Risks/study notes:** Naming-convention heuristic can false-positive/false-negative if project naming deviates.

## `remove_local_err.cocci`
- **Purpose:** Eliminates unnecessary `local_err` passthrough patterns.
- **Key symbols/config:** Removes local `Error *LOCAL_ERR`; rewrites `F2(..., &LOCAL_ERR); error_propagate(ERRP, LOCAL_ERR);` into direct `F2(..., ERRP)` (with/without assignment return).
- **Dependencies/integration:** Assumes callee accepts `Error **` with same propagation semantics.
- **Risks/study notes:** Guarded to avoid other uses of locals/errp, but complex flows may still require manual confirmation.

## `remove_muldiv64.cocci`
- **Purpose:** Simplifies trivial arithmetic case.
- **Key symbols/config:** `muldiv64(a, 1, b) -> a / b`.
- **Dependencies/integration:** Assumes exact equivalence for integer arithmetic in this special case.
- **Risks/study notes:** Check signedness/rounding expectations where `muldiv64` may have nuanced behavior in edge paths.

## `reset-type.cocci`
- **Purpose:** Major API migration adding `ResetType` parameter to reset hold/exit phase method implementations and call chains.
- **Key symbols/config:** Tracks assigned hold/exit function pointers, updates signatures `fn(Object *obj, ResetType type)`, updates parent chaining calls, plus special-case transforms (`device_phases_reset` uses `RESET_TYPE_COLD`, pass-through in `resettable_phase_hold/exit`, typedef updates, `isl_pmbus_vr` direct call fix).
- **Dependencies/integration:** Cross-directory run (`include`, `hw`, `target`); depends on precise method names and Coccinelle scripted position constraints.
- **Risks/study notes:** High blast radius; correctness depends on complete call-graph coverage and special-case list freshness; compile+runtime reset behavior validation is essential.

## `return_directly.cocci`
- **Purpose:** Simplifies return style by removing temporary variable passthrough.
- **Key symbols/config:** Rewrites `VAR = E; return VAR;` to `return E;` and removes declaration `T VAR;`.
- **Dependencies/integration:** Pattern constrained by `when != VAR` to reduce collisions.
- **Risks/study notes:** Ensure no debug/log side usage of variable exists in excluded paths; mostly readability cleanup.

## `round.cocci`
- **Purpose:** Canonicalizes manual round-up division patterns to `DIV_ROUND_UP`.
- **Key symbols/config:** Replaces `((e1)+e2-1)/(e2)` variants with `DIV_ROUND_UP(e1,e2)` and removes redundant wrapping parentheses.
- **Dependencies/integration:** Requires macro definition and expected integer semantics.
- **Risks/study notes:** Expression side effects remain a concern if operands are nontrivial; macro expansion behavior should be checked.

## `simplify_muldiv64.cocci`
- **Purpose:** Rewrites 32-bit multiplicand `muldiv64` calls into explicit 64-bit arithmetic.
- **Key symbols/config:** `muldiv64(a,b,c) -> (uint64_t) a * b / c` when `a,b` are 32-bit/int.
- **Dependencies/integration:** Assumes this form is semantically equivalent and preferable.
- **Risks/study notes:** Division-by-zero behavior unchanged but still possible; confirm signedness intent where `int32_t` participates.

## `swap_muldiv64.cocci`
- **Purpose:** Normalizes `muldiv64` argument order when first arg is 32-bit and second is 64-bit.
- **Key symbols/config:** `muldiv64(a,b,c) -> muldiv64(b,a,c)`.
- **Dependencies/integration:** Relies on commutativity of multiplication component and function semantics unaffected by argument order.
- **Risks/study notes:** Safe only if `muldiv64` has no arg-order side semantics (e.g., type-driven overload/macros).

## `tcg_gen_extract.cocci`
- **Purpose:** Optimizes TCG IR generation by replacing `shift-right + and-mask` with `tcg_gen_extract_*`.
- **Key symbols/config:** Matches `tcg_gen_shri_*` followed by `tcg_gen_andi_*` on same temp; Python checks mask is low-bit Mersenne (`(1<<n)-1`) and computes extract length; rewrites to `tcg_gen_extract_i32/i64/tl`.
- **Dependencies/integration:** Requires Coccinelle Python support and proper constant parsing; includes debug output to stderr.
- **Risks/study notes:** Constant-eval may fail with unresolved macros/header context; optimization intentionally skipped then; verify no intervening writes to `ret`.

## `timer-del-timer-free.cocci`
- **Purpose:** Removes redundant timer deletion before free.
- **Key symbols/config:** Deletes `timer_del(T);` when immediately followed by `timer_free(T);`.
- **Dependencies/integration:** Depends on updated `timer_free()` behavior that implicitly calls `timer_del()`.
- **Risks/study notes:** Pattern is local/adjacent; non-adjacent lifecycle patterns are untouched.

## `typecast.cocci`
- **Purpose:** Removes useless address cast.
- **Key symbols/config:** `(T *)&v -> &v` when `v` is already type `T`.
- **Dependencies/integration:** Minimal mechanical cleanup.
- **Risks/study notes:** Tabs/format context suggests narrow textual matching; unusual whitespace variants may be missed.

## `use-error_fatal.cocci`
- **Purpose:** Replaces manual fatal error handling with direct `&error_fatal` callback passing.
- **Key symbols/config:** Rewrites calls passing `&ERR` to `&error_fatal`; removes following `if (FAIL) { error_report_err(ERR); exit(EC); }`.
- **Dependencies/integration:** Assumes callee honors `Error **` semantics and `error_fatal` behavior matches explicit report+exit intent.
- **Risks/study notes:** `FAIL` condition is abstract in pattern; careless matching could remove logic if `FAIL` guarded extra side effects outside shown shape.

## `use-g_new-etc.cocci`
- **Purpose:** Converts manual GLib allocation arithmetic/casts to typed helpers (`g_new*`, `g_renew*`).
- **Key symbols/config:** `g_malloc(sizeof(T)) -> g_new(T,1)`, array forms with `n`, zeroed/try/realloc variants, and removes redundant casts `(T *)g_new...`.
- **Dependencies/integration:** Requires GLib typed allocation macros; improves readability and reduces size-calculation mistakes.
- **Risks/study notes:** Macro side effects on `n` should be checked if nontrivial expression; conversion assumes prior `sizeof(T) * n` intent without overflow guards.

