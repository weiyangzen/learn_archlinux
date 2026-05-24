# Research: sources/graphics/xserver/mi/miscanfill.h

Source group: `group-022507-821b0242ddbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/mi/miinitext.c`
- **Purpose:** Registers, toggles, and initializes built-in X server extensions.
- **Key symbols/config:** `staticExtensions[]` (compile-time gated by `#ifdef` flags like `RANDR`, `COMPOSITE`, `GLXEXT`), `EnableDisableExtension`, `InitExtensions`, `LoadExtensionList`.
- **Dependencies/integration:** Uses extension init entry points from `extinit.h`; integrates with server startup to build a unified extension module list.
- **Risks:** Name matching differs (`strcasecmp` in enable/disable vs `strcmp` in error path), `builtin` arg in `LoadExtensionList` is currently unused, and extension init order is critical (notably XFIXES before RENDER).
- **Study notes:** Trace call flow `AddStaticExtensions -> LoadExtensionList -> InitExtensions`; verify which extensions are truly runtime-disableable (`disablePtr != NULL`).

### `sources/graphics/xserver/mi/miinitext.h`
- **Purpose:** Public header for minimal extension-init API exposure.
- **Key symbols/config:** Declares `ListStaticExtensions(void)`.
- **Dependencies/integration:** Included where command-line/runtime extension toggling feedback is needed.
- **Risks:** Very narrow API surface; other functions in `.c` are externally visible but not declared here (declared elsewhere or implicitly internal by usage).
- **Study notes:** Treat as a thin interface header, not a full contract for `miinitext.c`.

### `sources/graphics/xserver/mi/miline.h`
- **Purpose:** Shared line-rasterization definitions/macros for mi/mfb/cfb families.
- **Key symbols/config:** Octant flags (`OCTANT1..8`), clipping macros (`OUTCODES`, `MIOUTCODES`), bias controls (`miSetZeroLineBias`, `FIXUP_ERROR`, `miGetZeroLineBias`), `miZeroClipLine`.
- **Dependencies/integration:** Works with per-screen private key (`miZeroLineScreenKeyRec`) set during screen init; consumed by line drawing implementations.
- **Risks:** Heavy macro logic and bitwise octant encoding are error-prone; private-data cast in `miGetZeroLineBias` is non-obvious and architecture-sensitive.
- **Study notes:** Keep Bresenham tie-break bias behavior in mind; it explains device-dependent thin-line pixel differences.

### `sources/graphics/xserver/mi/mioverlay.c`
- **Purpose:** Implements overlay/underlay window management, clipping, exposure, and movement/resize handling.
- **Key symbols/config:** `miInitOverlay`, dual private keys (`miOverlayWindowKeyRec`, `miOverlayScreenKeyRec`), underlay tree (`miOverlayTreeRec`), hooks for many `ScreenPtr` methods, `InOverlay` and `MakeTransparent` callbacks.
- **Dependencies/integration:** Deeply tied to core window validation (`ValidateTree`, `HandleExposures`, region math, shape handling); overlays replace/wrap normal screen/window ops.
- **Risks:** Very high state complexity (parallel tree + normal tree), frequent manual region ownership/transfers, sentinel-style valdata handling (`UnmapValData` casting), and expensive full-tree rebuild fallbacks.
- **Study notes:** Follow lifecycle in order: init hooks -> create/destroy tree nodes -> mark/validate -> exposure handling -> transparent updates; debug with focus on `underlayMarked` and `copyUnderlay`.

### `sources/graphics/xserver/mi/mioverlay.h`
- **Purpose:** Public API for overlay subsystem setup and helper operations.
- **Key symbols/config:** Callback typedefs `miOverlayTransFunc`, `miOverlayInOverlayFunc`; exported functions like `miInitOverlay`, `miOverlayComputeCompositeClip`, `miOverlaySetRootClip`.
- **Dependencies/integration:** Consumed by DDX drivers or overlay-aware subsystems to wire policy (which windows are overlay) and transparency behavior.
- **Risks:** API assumes caller provides coherent overlay classification and transparency implementation.
- **Study notes:** Pair header reading with `mioverlay.c` hook replacements to understand behavioral impact.

### `sources/graphics/xserver/mi/mipointer.c`
- **Purpose:** Core pointer/cursor movement, confinement, warping, and sprite synchronization logic.
- **Key symbols/config:** `miPointerInitialize`, `miPointerSetPosition`, `miPointerWarpCursor`, `miPointerMove`, per-device state `miPointerRec`, per-screen state via `miPointerScreenKeyRec`.
- **Dependencies/integration:** Bridges DIX input pipeline with sprite backends (`spriteFuncs`) and screen crossing logic (`screenFuncs`); integrates barrier constraints and event enqueue (`mieqEnqueue`).
- **Risks:** Shared global motion-event buffer (`mipointermove_events`), subtle screen-switch behavior, intentional float truncation on constraints, and correctness-sensitive CVE workaround path in cross-screen warp.
- **Study notes:** Distinguish no-event state update (`miPointerMoveNoEvent`) from event-producing path; this separation is key for lock/race safety.

### `sources/graphics/xserver/mi/mipointer.h`
- **Purpose:** Interface contract for pointer sprite/screen backends and core pointer helpers.
- **Key symbols/config:** `miPointerSpriteFuncRec`, `miPointerScreenFuncRec`, exported control functions (`miPointerSetPosition`, `miPointerUpdateSprite`, etc.), private keys.
- **Dependencies/integration:** Implemented by DDX cursor/screen code; consumed by core input and sprite layers.
- **Risks:** Backend callbacks must obey threading/locking expectations implied by `mipointer.c`.
- **Study notes:** Use as the entry map for callback responsibilities before diving into implementation.

### `sources/graphics/xserver/mi/mipointrst.h`
- **Purpose:** Internal per-screen pointer private structure definition.
- **Key symbols/config:** `miPointerScreenRec` (sprite funcs, screen funcs, `waitForUpdate`, `showTransparent`, wrapped `CloseScreen`).
- **Dependencies/integration:** Shared between `mipointer.c` and pointer/sprite glue.
- **Risks:** Flags (`waitForUpdate`, `showTransparent`) materially affect cursor rendering timing/visibility.
- **Study notes:** Small header, but central to interpreting pointer behavior toggles.

### `sources/graphics/xserver/mi/mipoly.c`
- **Purpose:** Polygon fill implementation (convex fast path + general edge-table scan conversion).
- **Key symbols/config:** Edge/AET builders (`miCreateETandAET`, `miloadAET`, `miInsertionSort`), fill drivers (`miFillConvexPoly`, `miFillGeneralPoly`, `miFillPolygon`), fill-rule handling (EvenOdd/Winding).
- **Dependencies/integration:** Uses scanfill macros from `miscanfill.h`, data structures from `mipoly.h`, and outputs via `GC->ops->FillSpans`.
- **Risks:** In-place point translation/modification, many manual allocations/region-like buffers, and silent fallback behavior on malformed/non-convex inputs in convex path.
- **Study notes:** Compare convex vs general path performance/assumptions; verify caller expectations around mutable point arrays.

### `sources/graphics/xserver/mi/mipoly.h`
- **Purpose:** Data structures and macros for polygon scan conversion.
- **Key symbols/config:** `EdgeTableEntry`, `ScanLineList`, `EdgeTable`, `SLLSPERBLOCK`, `NUMPTSTOBUFFER`, `EVALUATEEDGE*` macros.
- **Dependencies/integration:** Used by `mipoly.c`; depends on Bresenham struct/macros (`BRESINFO`) from scanfill utilities.
- **Risks:** Macro-heavy update/removal logic is hard to reason about and easy to break.
- **Study notes:** Understand AET ordering + winding links (`nextWETE`) before changing fill logic.

### `sources/graphics/xserver/mi/mipolypnt.c`
- **Purpose:** Draws points via span filling.
- **Key symbols/config:** `miPolyPoint`; converts coordinate modes, optionally translates by drawable origin, forces temporary `FillSolid`.
- **Dependencies/integration:** Uses `ChangeGC`/`ValidateGC` and `FillSpans`.
- **Risks:** Mutates input point array in-place and temporarily mutates GC fill style (must restore correctly).
- **Study notes:** Good example of old mi pattern: convert to spans instead of dedicated point raster loops.

### `sources/graphics/xserver/mi/mipolyrect.c`
- **Purpose:** Draws rectangle outlines with optimized path for wide solid miter joins.
- **Key symbols/config:** `miPolyRectangle`; optimized decomposition into filled rect strips when conditions match; otherwise emits 5-point polyline loop.
- **Dependencies/integration:** Calls `PolyFillRect` or `Polylines` via GC ops.
- **Risks:** Integer bound clamping macros (`MINBOUND/MAXBOUND/MAXUBOUND`) hide saturation behavior; edge cases for zero width/height handled specially.
- **Study notes:** Performance path depends on line attributes (`LineSolid`, `JoinMiter`, `lineWidth != 0`).

### `sources/graphics/xserver/mi/mipolyseg.c`
- **Purpose:** Implements PolySegment by dispatching each segment as a 2-point polyline.
- **Key symbols/config:** `miPolySegment`.
- **Dependencies/integration:** Thin wrapper over `GC->ops->Polylines`.
- **Risks:** No batching; potentially higher call overhead for large segment lists.
- **Study notes:** Semantics are straightforward, but performance tuning likely belongs in lower-level `Polylines` backend.

### `sources/graphics/xserver/mi/mipolytext.c`
- **Purpose:** Machine-independent PolyText/ImageText helpers for 8-bit and 16-bit strings.
- **Key symbols/config:** `miPolyText8/16`, `miImageText8/16`, `GetGlyphs`, `PolyGlyphBlt`, `ImageGlyphBlt`.
- **Dependencies/integration:** Uses font metrics/glyph lookup (`dixfontstr.h`, font structs) and GC text blit ops.
- **Risks:** Fixed `charinfo[255]` buffer reflects protocol chunking assumptions; incorrect caller chunking could overflow expectations.
- **Study notes:** `miPolyText*` returns new x advance; `miImageText*` only draws.

### `sources/graphics/xserver/mi/mipushpxl.c`
- **Purpose:** Implements PushPixels by converting a 1bpp stencil bitmap into filled spans on destination drawable.
- **Key symbols/config:** `miPushPixels`, bit-order conversion macros, word/bit constants (`PPW`, `PWSH`, etc.), span batching (`NPT`).
- **Dependencies/integration:** Pulls scanlines via `GetSpans` from source pixmap and pushes via `FillSpans` in destination GC.
- **Risks:** Explicitly fragile bit-order logic (“not quite right” comment), assumes mfb-like bitmap layout/padding, and is architecture-format sensitive.
- **Study notes:** If debugging rendering mismatches, inspect endianness/bitmapBitOrder paths first.

### `sources/graphics/xserver/mi/miscanfill.h`
- **Purpose:** Shared Bresenham-style macros/struct for scanline edge stepping in filled-shape rasterization.
- **Key symbols/config:** `BRESINITPGON`, `BRESINCRPGON`, `BRESINFO`, struct-based wrappers.
- **Dependencies/integration:** Used by polygon/shape fill implementations (notably `mipoly.c`).
- **Risks:** Macro arithmetic and sign handling are subtle; small edits can shift pixel inclusion rules.
- **Study notes:** Comments explain half-pixel bias logic for inside/outside edge selection; preserve this when refactoring.

### `sources/graphics/xserver/mi/miscrinit.c`
- **Purpose:** Core machine-independent screen initialization and screen-pixmap bootstrapping.
- **Key symbols/config:** `miScreenInit`, `miCreateScreenResources`, `miModifyPixmapHeader`, private init parms struct, `miSetZeroLineBias`.
- **Dependencies/integration:** Wires many default `ScreenPtr` hooks (`ValidateTree`, exposure/paint/move/resize handlers), optional MIT-SHM registration, screen pixmap creation timing.
- **Risks:** Temporary use of `pScreen->devPrivate` as transport state before resources creation, pointer/integer cast for zero-line bias private data, and bifurcated `width==0` path.
- **Study notes:** Understand two-phase init: `miScreenInit` seeds parameters; `CreateScreenResources` creates/attaches actual screen pixmap.

### `sources/graphics/xserver/mi/misprite.c`
- **Purpose:** Software sprite (cursor) implementation with save-under/restore, damage tracking, and screen/colormap wrappers.
- **Key symbols/config:** `miSpriteInitialize`, sprite method table (`miSpritePointerFuncs`), cursor state `miCursorInfoRec`, screen private `miSpriteScreenRec`, damage hooks.
- **Dependencies/integration:** Builds atop `mipointer` and `miDC*` cursor drawing backends; wraps `SourceValidate`, `CopyWindow`, `InstallColormap`, `StoreColors`, `BlockHandler`.
- **Risks:** High interaction complexity (damage enable/disable windows), global device iteration, potential flicker path (`SetCursor` TODO), and strict assumptions about master/floating devices.
- **Study notes:** Cursor lifecycle is: remove on overlap/damage, save-under at block handler, restore before sleep; follow `isUp/shouldBeUp/checkPixels`.

### `sources/graphics/xserver/mi/misprite.h`
- **Purpose:** Public declarations for software sprite init and low-level miDC cursor primitives.
- **Key symbols/config:** `miSpriteInitialize`, `miDCRealizeCursor`, `miDCPutUpCursor`, `miDCSaveUnderCursor`, `miDCRestoreUnderCursor`.
- **Dependencies/integration:** Consumed by DDX layers choosing software cursor path.
- **Risks:** Low-level miDC calls imply framebuffer read/write correctness requirements not enforced by this header.
- **Study notes:** Use with `misprite.c` to map high-level policy to low-level draw/save/restore primitives.

### `sources/graphics/xserver/mi/mistruct.h`
- **Purpose:** Defines shared MI dash-state structure.
- **Key symbols/config:** `miDashRec` (`pt`, Bresenham error terms, dash state, `newLine` marker).
- **Dependencies/integration:** Used by dashed-line drawing code in MI line modules.
- **Risks:** Minimal; correctness depends on consumers maintaining dash state transitions consistently.
- **Study notes:** Small but important for dashed rendering continuity across segment boundaries.

### `sources/graphics/xserver/mi/mivalidate.h`
- **Purpose:** Declares validate-time per-window data layout.
- **Key symbols/config:** `ValidateRec` union with `before` (`oldAbsCorner`, `borderVisible`, `resized`) and `after` (`exposed`, `borderExposed`) views.
- **Dependencies/integration:** Used throughout tree validation/exposure paths (`miValidateTree`, overlay variants, move/resize logic).
- **Risks:** Union overlay makes lifecycle/order important; stale interpretation of before/after fields can corrupt exposure logic.
- **Study notes:** Track when code expects `before` vs `after` semantics during validate phases.

### `sources/graphics/xserver/mi/mivaltree.c`
- **Purpose:** Core window clip recomputation and exposure calculation (`miValidateTree` and helpers).
- **Key symbols/config:** `miComputeClips`, `miValidateTree`, `miShapedWindowIn`, transparent-treatment macro for COMPOSITE manual redirection.
- **Dependencies/integration:** Central to window system correctness; interacts with shape, composite redirection, visibility events, and clip notifications.
- **Risks:** Complex region arithmetic with many state-dependent branches (`VTKind`, moved/mapped/broken paths), performance-sensitive overlap heuristics, and delicate treatment of redirected/transparent windows.
- **Study notes:** Read top-level `miValidateTree` flow first, then recursive `miComputeClips`; verify invariants around `valdata`, `clipList`, and `borderClip` across transitions.

