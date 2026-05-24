# Research: sources/graphics/wlroots/include/wlr/util/transform.h

Source group: `group-022296-5e0edd74680d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/wlr/util/addon.h`

- **Purpose**
  - Defines a generic addon attachment mechanism: attach per-owner extension objects to a `wlr_addon_set`, retrieve them, and tear them down safely.
- **Important symbols/config**
  - `WLR_USE_UNSTABLE` required; header is explicitly unstable.
  - `struct wlr_addon_set` holds internal `wl_list addons`.
  - `struct wlr_addon_interface { name, destroy }`; `destroy` must call `wlr_addon_finish()`.
  - Lifecycle APIs: `wlr_addon_set_init/finish`, `wlr_addon_init/finish`, lookup `wlr_addon_find`.
- **Dependencies**
  - Wayland list primitives via `wayland-server-core.h` (`struct wl_list`).
- **Integration role**
  - Provides a reusable pattern for compositor subsystems to register optional per-object state without modifying core object structs.
- **Risks**
  - Unstable API may change without compatibility guarantees.
  - Lifetime hazards: forgetting `wlr_addon_finish()` in destroy path can leave list/link corruption or stale entries.
  - Owner identity is raw `const void *`; correctness depends on pointer stability and consistent interface pairing.
- **Study notes**
  - Trace implementation for ordering guarantees in `*_finish`.
  - Check call sites for one-addon-per-(owner,impl) assumptions and duplicate handling.

---

## `sources/graphics/wlroots/include/wlr/util/box.h`

- **Purpose**
  - Rectangle geometry utilities for integer (`wlr_box`) and floating (`wlr_fbox`) coordinates with explicit inclusive/exclusive edge semantics.
- **Important symbols/config**
  - Stable wlroots interface.
  - Core ops: closest point, intersection, point/box containment, emptiness checks, transform.
  - `NULL` box arguments are treated as empty by functions “below”.
  - Extra helpers (`wlr_box_intersects`, `wlr_box_equal`, `wlr_fbox_equal`) gated by `WLR_USE_UNSTABLE`.
- **Dependencies**
  - `stdbool.h`, `wayland-server-protocol.h` for `enum wl_output_transform`.
- **Integration role**
  - Fundamental geometry layer used by layout, damage tracking, input hit-testing, and output transform pipelines.
- **Risks**
  - Edge semantics are easy to misuse (right/bottom exclusive).
  - Empty-box behavior + `NULL` acceptance can hide caller bugs if not validated.
  - Transform correctness depends on matching `width/height` frame of reference.
- **Study notes**
  - Validate how transform functions map rotated/flipped outputs.
  - Compare int vs float variants where precision matters (damage vs rendering).

---

## `sources/graphics/wlroots/include/wlr/util/edges.h`

- **Purpose**
  - Bitmask enum for directional edges (top/bottom/left/right) and none.
- **Important symbols/config**
  - `enum wlr_edges`: `WLR_EDGE_NONE`, `TOP`, `BOTTOM`, `LEFT`, `RIGHT` using bit shifts.
  - Stable interface.
- **Dependencies**
  - None beyond standard C enum usage.
- **Integration role**
  - Shared flag type for resize/move constraints, anchor edges, and directional geometry operations.
- **Risks**
  - Bitmask combinations require bitwise handling; equality checks can be incorrect in callers.
- **Study notes**
  - Audit downstream for assumptions about single-edge vs multi-edge combinations.

---

## `sources/graphics/wlroots/include/wlr/util/log.h`

- **Purpose**
  - Central logging API/macros with verbosity control, pluggable callback, and source-location-prefixed messages.
- **Important symbols/config**
  - `enum wlr_log_importance`: `SILENT`, `ERROR`, `INFO`, `DEBUG`.
  - `wlr_log_init`, `wlr_log_get_verbosity`.
  - Low-level emitters: `_wlr_log`, `_wlr_vlog` with GCC `printf` format checking.
  - Macros: `wlr_log`, `wlr_vlog`, `wlr_log_errno`.
  - `_WLR_REL_SRC_DIR` affects filename prefix stripping.
  - Dual macro definitions for C23 (`__VA_OPT__`) vs pre-C23 (`##__VA_ARGS__`).
- **Dependencies**
  - `stdbool.h`, `stdarg.h`, `string.h`, `errno.h`; compiler feature macros; optional GCC attributes.
- **Integration role**
  - Uniform diagnostics across wlroots modules and consumers; supports redirecting logs into compositor-specific logging systems.
- **Risks**
  - Macro-based formatting can hide argument mismatches on non-GCC compilers.
  - `wlr_log_errno` depends on current `errno`; caller must preserve it if needed.
  - Source path exposure unless `_WLR_REL_SRC_DIR` is configured.
- **Study notes**
  - Inspect default logger behavior when callback is `NULL`.
  - Verify thread-safety expectations for callback and global verbosity state.

---

## `sources/graphics/wlroots/include/wlr/util/region.h`

- **Purpose**
  - Region (pixman region32) manipulation helpers for scaling, transforms, expansion, rotated bounds, and point confinement.
- **Important symbols/config**
  - Stable interface.
  - APIs: `wlr_region_scale`, `wlr_region_scale_xy`, `wlr_region_transform`, `wlr_region_expand`, `wlr_region_rotated_bounds`, `wlr_region_confine`.
  - Scaling docs emphasize conservative rounding to avoid shrinking when scale >= 1.
- **Dependencies**
  - `pixman.h` (`pixman_region32_t`), `wayland-server-protocol.h` (`wl_output_transform`), `stdbool.h`.
- **Integration role**
  - Core for damage tracking and coordinate-space conversions between logical/output/transformed spaces.
- **Risks**
  - Incorrect scale/transform order can over/under-invalidate render regions.
  - `distance` for expand must be non-negative; caller misuse can violate assumptions.
  - Confine operation depends on old point being inside region; callers must handle false return.
- **Study notes**
  - Review implementation rounding strategy to understand exact pixel coverage guarantees.
  - Map typical call chains with output scale + transform in renderer/compositor paths.

---

## `sources/graphics/wlroots/include/wlr/util/transform.h`

- **Purpose**
  - Output transform algebra utilities: invert, compose, and apply transform to coordinates.
- **Important symbols/config**
  - `WLR_USE_UNSTABLE` required; unstable API.
  - Functions: `wlr_output_transform_invert`, `wlr_output_transform_compose`, `wlr_output_transform_coords`.
- **Dependencies**
  - `wayland-server-protocol.h` for `enum wl_output_transform`.
- **Integration role**
  - Canonical helper layer for consistent transform math across rendering, input mapping, and output-space conversions.
- **Risks**
  - Unstable surface can change behavior/signatures.
  - Coordinate transform API operates on integer pointers; precision/rounding concerns when mixed with float geometry.
  - Composition order matters (`tr_a` then `tr_b`); misuse can silently rotate/flip wrong direction.
- **Study notes**
  - Confirm transform composition conventions against Wayland output transform definitions.
  - Cross-check with `box`/`region` transform helpers for consistent ordering semantics.

