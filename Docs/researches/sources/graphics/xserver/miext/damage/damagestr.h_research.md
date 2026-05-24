# Research: sources/graphics/xserver/miext/damage/damagestr.h

Source group: `group-022509-a4d28f47da1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/miext/damage/damage.c`

- **Purpose:** Core implementation of Xorg’s Damage extension tracking. It intercepts drawing/rendering paths, computes affected regions, and reports or accumulates damage per `Drawable`/`Pixmap`/`Window`.
- **Important symbols/config:**
  - Wrapper macros `wrap`/`unwrap` and many hook functions (`damageCreateGC`, `damageComposite`, `damageCopyWindow`, etc.).
  - Private keys: `damageScrPrivateKey`, `damagePixPrivateKey`, `damageGCPrivateKey`, `damageWinPrivateKey`.
  - Damage lifecycle API: `DamageSetup`, `DamageCreate`, `DamageRegister`, `DamageUnregister`, `DamageDestroy`, `DamageSubtract`, `DamageReportDamage`.
  - Reporting modes in behavior switch: raw, delta, bounding-box, non-empty, none.
  - Deferred reporting mechanism: `reportAfter` + `pendingDamage` + `damageRegionProcessPending`.
- **Dependencies:** X server internals (`scrnintstr.h`, `windowstr.h`, `gcstruct.h`, region ops), Render (`mipict.h`, `PictureScreenPtr` hooks), font/glyph internals (`libxfont2`, `xfont2_query_glyph_extents`), private storage (`dix*Private*` APIs).
- **Integration role:** Acts as a cross-cutting instrumentation layer over GC ops and Render ops, plus window/pixmap lifecycle hooks. It is installed per-screen in `DamageSetup` and used by DDX/compositor-like consumers to know what changed.
- **Risks/edge cases:**
  - Hooking complexity: incorrect wrap/unwrap ordering can recurse or skip underlying ops.
  - Coordinate-space fragility (window/pixmap/screen translations, `COMPOSITE`/`ROOTLESS` paths).
  - Bounding approximations for some primitives can over-report damage (performance cost) or under-report if assumptions break.
  - State consistency depends on correct register/unregister and pixmap-switch handling (`SetWindowPixmap` migration logic).
  - `internalLevel` filtering can hide non-internal damage if mismanaged.
- **Study notes:** Start with call flow `DamageSetup` → op hooks → `damageRegionAppend` → `DamageReportDamage`; then trace lifecycle functions (`DamageRegister/Unregister/Destroy`) and deferred path (`DamageSetReportAfterOp` + process pending).

## `sources/graphics/xserver/miext/damage/damage.h`

- **Purpose:** Public API contract for consumers of the Damage extension module.
- **Important symbols/config:**
  - Opaque handle `DamagePtr`.
  - `DamageReportLevel` enum defines semantic reporting policy.
  - Callback types: `DamageReportFunc`, `DamageDestroyFunc`, and screen-level override hooks (`DamageScreenFuncsRec`).
  - Public entry points for setup, lifecycle, region handling, deferred reporting, and screen funcs access.
- **Dependencies:** Requires X server core types (`ScreenPtr`, `DrawablePtr`, `RegionPtr`, `Bool`) from surrounding headers included by users.
- **Integration role:** Boundary between internal implementation and callers (DDX/drivers/extensions) that create listeners, register them to drawables, and consume damage notifications.
- **Risks/edge cases:**
  - API has legacy compatibility call `DamageDamageRegion` explicitly marked as discouraged.
  - `DamageDrawInternal` is global-per-screen stateful; misuse can suppress expected callbacks.
- **Study notes:** Map each API to its implementation in `damage.c`; especially understand when callers should use `DamageRegionAppend`/`DamageRegionProcessPending` around async submission.

## `sources/graphics/xserver/miext/damage/damagestr.h`

- **Purpose:** Internal/private structures and helper macros backing Damage implementation.
- **Important symbols/config:**
  - `DamageRec`: linked-list membership (`pNext`, `pNextWin`), accumulated `damage`, `pendingDamage`, reporting config, callbacks, drawable/screen association.
  - `DamageScrPrivRec`: per-screen wrapped original function pointers plus extension function table and internal tracking state.
  - `DamageGCPrivRec`: saved original `GCFuncs`/`GCOps`.
  - Macros for accessing devPrivates (`damageScrPriv`, `damageGetPixPriv`, `damageGetGCPriv`, `damageGetWinPriv`, etc.).
- **Dependencies:** `damage.h`, GC/picture/private infrastructure headers (`gcstruct.h`, `privates.h`, `picturestr.h`).
- **Integration role:** Defines storage schema that enables function interposition and per-object attachment without exposing internals in public API.
- **Risks/edge cases:**
  - Macro-heavy access patterns are easy to misuse and can hide side effects.
  - Typo macro `damgeSetPixPriv` (spelling) suggests historical cruft; likely unused, but a maintenance hazard.
- **Study notes:** Treat this as the “data model” for `damage.c`; cross-reference each struct field with where it is mutated/report-consumed.

## `sources/graphics/xserver/miext/damage/meson.build`

- **Purpose:** Build definition for compiling and exporting Damage module artifacts.
- **Important symbols/config:**
  - Builds static library `libxserver_miext_damage` from `damage.c`.
  - Declares installable headers `damage.h`, `damagestr.h` when `build_xorg` is enabled.
  - Uses shared include/dependency sets: `inc`, `common_dep`.
- **Dependencies:** Meson project-level variables/options (`build_xorg`, `xorgsdkdir`, `common_dep`).
- **Integration role:** Connects module into overall X server build graph and SDK header installation path.
- **Risks/edge cases:**
  - Static-only target means linkage/visibility depends on top-level aggregation.
  - Header install gated by `build_xorg`; downstream SDK consumers depend on that flag.
- **Study notes:** Verify where `libxserver_miext_damage` is linked in parent Meson files to understand runtime inclusion path.

