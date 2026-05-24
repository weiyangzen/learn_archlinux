# Research: sources/gaming/gamescope/scripts/00-gamescope/common/inspect.lua

Source group: `group-017864-3713befb3477`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/scripts/00-gamescope/common/inspect.lua`

**Purpose**
- Vendored/modified `inspect.lua` utility for producing human-readable string dumps of Lua values, especially tables, with cycle handling and metatable visibility.

**Important symbols/configuration**
- `inspect.inspect(root, options)` and callable metatable (`inspect(root, options)`).
- Options:
- `depth` (max recursion depth, default `math.huge`)
- `newline` (default `"\n"`)
- `indent` (default `"  "`)
- `process` (preprocessing callback applied recursively with path context)
- Sentinels: `inspect.KEY`, `inspect.METATABLE` used in `process` path tracking.
- Internal helpers:
- String escaping/quoting: `escape`, `smartQuote`
- Key ordering: `sortKeys`, `getKeys`
- Cycle counting: `countCycles`
- Recursive transform support: `processRecursive`
- Object id assignment for non-primitive/cyclic references: `Inspector:getId`

**Dependencies**
- Lua standard libs (`math`, `string`, `table`, `next`, `setmetatable`, `getmetatable`).
- Optional `compat53.module` shim when running on Lua `<5.3`.
- No explicit dependency on gamescope APIs in this file.

**Integration role**
- Shared diagnostic/introspection primitive for scripts under `common/`; likely used to log/debug complex tables and nested structures consistently.

**Risks**
- Defines global `inspect` (not `local`), so namespace collision is possible in shared Lua state.
- Performance cost can be high on large/deep graphs (`countCycles` full traversal + render traversal).
- `process` callback can transform keys/values and metatables; misuse can silently alter output semantics or drop keys (`nil`-filtered keys).

**Study notes**
- Sequence detection is contiguous from index `1` until first `nil`; sparse arrays become keyed entries.
- Metatables are rendered as `<metatable> = ...` only when metatable is a table.
- Depth limiting emits `{...}` for tables beyond threshold.

---

## `sources/gaming/gamescope/scripts/00-gamescope/common/modegen.lua`

**Purpose**
- Utilities for generating/updating display mode timing fields (`h*`, `v*`, totals, clock/refresh math).

**Important symbols/configuration**
- Namespace table: `gamescope.modegen`.
- Mutators on a `mode` table:
- `adjust_front_porch(mode, vfp)` preserves existing vertical sync width/back porch while changing front porch.
- `set_h_timings(mode, hfp, hsync, hbp)` sets `hsync_start/end`, `htotal`.
- `set_v_timings(mode, vfp, vsync, vbp)` sets `vsync_start/end`, `vtotal`.
- `set_resolution(mode, width, height)` sets `hdisplay`, `vdisplay`.
- Calculators:
- `calc_max_clock(mode, refresh)` => `floor(((htotal*vtotal*refresh)+999)/1000)` (rounded-up divide by 1000 style).
- `calc_vrefresh(mode, refresh)` actually computes from `mode.clock`: `floor((1000*clock)/(htotal*vtotal))` (second parameter unused).

**Dependencies**
- Global `gamescope` table, `math.floor`.
- Expects `mode` to already carry timing fields (`hdisplay`, `vdisplay`, etc.).

**Integration role**
- Core timing math helper likely used by scripts that build/patch DRM-like mode structures before submitting to gamescope internals.

**Risks**
- All APIs mutate `mode` in place; callers must avoid unintended shared-state side effects.
- `calc_vrefresh` signature includes unused `refresh` arg (potential API confusion/bug magnet).
- No validation (negative/zero totals, missing fields) and no overflow/precision guards.

**Study notes**
- `calc_max_clock` comment notes LuaJIT lacks `//`; formula is integer math workaround.
- Vertical porch adjustment intentionally keeps `vsync` and `vbp` constant while shifting sync window.

---

## `sources/gaming/gamescope/scripts/00-gamescope/common/util.lua`

**Purpose**
- Small global utility wrappers for index adjustment and log-level-specific logging helpers.

**Important symbols/configuration**
- `zero_index(index)` returns `index + 1` (name implies translation from 0-based input to Lua’s 1-based indexing).
- Logging wrappers:
- `error(text)` -> `gamescope.log(gamescope.log_priority.error, text)`
- `warn(text)` -> priority `warning`
- `info(text)` -> priority `info`
- `debug(text)` -> priority `debug`

**Dependencies**
- Global `gamescope.log` and `gamescope.log_priority`.
- Overrides Lua global `error` function name in this script scope/global environment.

**Integration role**
- Convenience layer for consistent logging calls from other scripts and reducing repeated priority boilerplate.

**Risks**
- Rebinding `error` can shadow/break expected Lua builtin `error(...)` behavior for exception throwing.
- Functions are global (not namespaced), increasing collision risk in shared Lua runtime.
- `zero_index` naming may be ambiguous; behavior is “to one-based,” not “to zero-based.”

**Study notes**
- If exception semantics are needed elsewhere, this `error` wrapper can cause subtle debugging issues; call sites should be reviewed for intent (log vs throw).

